from flask import Flask, render_template, send_from_directory
from flask_socketio import SocketIO, emit
import yt_dlp
import os
import uuid

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

DOWNLOAD_FOLDER = 'downloads'
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

class MyLogger:
    def debug(self, msg):
        if "ERROR" in msg: print(msg)
    def warning(self, msg): pass
    def error(self, msg): print(f"LOG ERROR: {msg}")

def progress_hook(d):
    if d['status'] == 'downloading':
        p_str = d.get('_percent_str', '0%').replace('%', '').strip()
        try:
            p_float = float(p_str)
            # Envia apenas o float limpo
            socketio.emit('progress', {'percentage': p_float})
        except ValueError:
            pass # Ignora se não for possível converter

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('start_download')
def handle_download(data):
    url = data.get('url')
    format_choice = data.get('format')
    file_id = str(uuid.uuid4())

    # CONFIGURAÇÕES PARA BYPASS DE ERRO 403
    ydl_opts = {
        'logger': MyLogger(),
        'progress_hooks': [progress_hook],
        'outtmpl': f'{DOWNLOAD_FOLDER}/{file_id}.%(ext)s',
        'nocheckcertificate': True,
        'quiet': True,
        'no_warnings': True,
        'extractor_args': {'youtube': {'player_client': ['android', 'web']}},
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Cache-Control': 'no-cache',
        }
    }

    if format_choice == 'mp3':
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        # Tenta baixar o melhor formato MP4 disponível diretamente para evitar erros de merge complexos
        ydl_opts.update({
            'format': 'best[ext=mp4]/best',
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extrai informações sem baixar primeiro para validar
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            
            # Ajuste de extensão para MP3 após o post-processor
            if format_choice == 'mp3':
                filename = filename.rsplit('.', 1)[0] + '.mp3'
            
            final_name = os.path.basename(filename)
            emit('complete', {
                'download_link': f'/get-file/{final_name}', 
                'title': info.get('title', 'Video')
            })
    except Exception as e:
        print(f"Erro crítico: {str(e)}")
        emit('error', {'message': "O YouTube bloqueou a requisição (403). Tente outro link ou verifique sua conexão."})

@app.route('/get-file/<filename>')
def get_file(filename):
    return send_from_directory(DOWNLOAD_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)