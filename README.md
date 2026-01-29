# whisper-transcriber

Transcribe archivos de audio/video con OpenAI Whisper. Coloca tus archivos en `audio/` y los textos saldran en `transcripts/`.

## Requisitos
- Python 3.9+
- FFmpeg en el sistema
- (Opcional) GPU NVIDIA con CUDA para acelerar

## Instalacion local
1) Crear entorno virtual (opcional):
   - `python -m venv .venv`
   - `./.venv/Scripts/Activate.ps1` (Windows)
2) Instalar dependencias:
   - `pip install -r requirements.txt`
   - Instalar PyTorch segun tu CUDA desde https://pytorch.org/get-started/locally/
3) Verifica FFmpeg:
   - `ffmpeg -version`

## Uso local
1) Copia tus archivos en `audio/`
2) Ejecuta:
   - `python transcribe.py`
3) Revisa los resultados en `transcripts/`

## Uso con Docker
Construir y ejecutar con GPU (CUDA):
- `docker compose up --build`

Los volumenes estan montados:
- `./audio` -> `/app/audio`
- `./transcripts` -> `/app/transcripts`

## Notas
- El script detecta automaticamente si hay GPU (`cuda`) o usa CPU.
- Archivos soportados: `.mp3`, `.wav`, `.m4a`, `.flac`, `.aac`, `.mp4`.
