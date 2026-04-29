#!/bin/bash
set -e
echo "=== JARVIS ARM64 Pi5 Setup ==="
sudo apt-get update -qq
sudo apt-get install -y python3.11 python3.11-venv portaudio19-dev ffmpeg nodejs npm
python3.11 -m venv venv && source venv/bin/activate
pip install --upgrade pip
pip install openai-whisper edge-tts pyaudio chromadb python-dotenv groq fastapi uvicorn psutil pillow
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5:1.5b  # 1.5B fits Pi 5 with 8GB
sed -i 's/LOCAL_MODEL.*/LOCAL_MODEL = "qwen2.5:1.5b"/' jarvis.py
sudo cp deploy/raspberry_pi/jarvis.service /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable jarvis && sudo systemctl start jarvis
echo "JARVIS running on Pi. Check: sudo systemctl status jarvis"
