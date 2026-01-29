import whisper
import torch
import os

# Detectar si hay GPU disponible
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Usando dispositivo: {device}")

# Cargar el modelo Whisper (puedes cambiar "base" por "medium" o "large" si tienes suficiente VRAM)
model = whisper.load_model("base", device=device)

# Directorios
AUDIO_DIR = "audio"
OUTPUT_DIR = "transcripts"

# Crear carpeta de salida si no existe
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Procesar todos los archivos de audio en la carpeta
for filename in os.listdir(AUDIO_DIR):
    if filename.lower().endswith((".mp3", ".wav", ".m4a", ".flac", ".aac", ".mp4")):
        audio_path = os.path.join(AUDIO_DIR, filename)
        print(f"🔊 Transcribiendo: {filename}")
        result = model.transcribe(audio_path)
        output_path = os.path.join(OUTPUT_DIR, filename + ".txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result["text"])
        print(f"✅ Guardado en: {output_path}")
