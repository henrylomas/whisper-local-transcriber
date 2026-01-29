FROM nvidia/cuda:12.1.1-runtime-ubuntu22.04

# Instalar Python 3, pip y dependencias necesarias
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        python3 python3-pip python3-venv \
        ffmpeg git build-essential libsndfile1 && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Actualizar pip y herramientas
RUN python3 -m pip install --upgrade pip setuptools wheel

# Instalar PyTorch con soporte CUDA (ajusta cu121 según tu versión de CUDA)
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Instalar Whisper
RUN pip install git+https://github.com/openai/whisper.git

COPY transcribe.py .

CMD ["python3", "transcribe.py"]
