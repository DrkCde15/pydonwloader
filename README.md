# 🎬 PyDownloader Pro 🐍

Uma aplicação web moderna para download de vídeos e áudios do YouTube. O projeto utiliza processamento assíncrono para fornecer uma experiência de usuário fluida com atualizações de progresso em tempo real.

## 🚀 Funcionalidades

* **Download de Vídeo (MP4):** Captura a melhor qualidade disponível com áudio integrado.
* **Extração de Áudio (MP3):** Converte vídeos para áudio de alta qualidade (192kbps) automaticamente via FFmpeg.
* **Interface:** Design responsivo em Dark Mode construído com Tailwind CSS e Glassmorphism.
* **Progresso Real-time:** Barra de progresso dinâmica via WebSockets (Socket.io) para evitar o congelamento da interface.
* **Bypass de Bloqueios:** Implementação de headers customizados e emulação de clientes mobile para evitar erros.

## 🛠️ Tecnologias Utilizadas

* **Backend:** [Python](https://www.python.org/) + [Flask](https://flask.palletsprojects.com/)
* **Comunicação:** [Flask-SocketIO](https://flask-socketio.readthedocs.io/) (WebSockets)
* **Engine de Download:** [yt-dlp](https://github.com/yt-dlp/yt-dlp)
* **Processamento de Mídia:** [FFmpeg](https://www.ffmpeg.org/download.html)
* **Frontend:** HTML5, Tailwind CSS, JavaScript (Vanilla)

## 📦 Como Instalar e Rodar

### 1. Pré-requisitos

Certifique-se de ter o **FFmpeg** instalado no seu sistema.

* **Linux:** `sudo apt install ffmpeg`
* **macOS:** `brew install ffmpeg`
* **Windows:** Baixe o binário e adicione ao seu PATH. Link: https://www.ffmpeg.org/download.html

### 2. Clonar o Repositório

```bash
git clone https://github.com/seu-usuario/pydownloader-pro.git
cd pydownloader-pro

```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt

```

### 4. Executar a Aplicação

```bash
python app.py

```

Acesse `http://localhost:5000` no seu navegador, cole o link do youtube e faça sua escolha.

---