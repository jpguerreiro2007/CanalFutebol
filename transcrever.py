import os
import json
import subprocess
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extrair_audio_e_transcrever(video_path="temp/bruto.mp4"):
    audio_temp = "temp/audio_groq.mp3"
    
    # Extrai áudio leve em mono 16kHz para economizar banda e RAM
    subprocess.run([
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-ac", "1", "-ar", "16000", "-b:a", "48k",
        audio_temp
    ], check=True)

    print("Enviando áudio para transcrição na Groq...")
    with open(audio_temp, "rb") as file:
        transcription = client.audio.transcriptions.create(
            file=(audio_temp, file.read()),
            model="whisper-large-v3",
            response_format="verbose_json",
            timestamp_granularities=["word", "segment"],
            language="pt"
        )

    with open("temp/transcricao.json", "w", encoding="utf-8") as f:
        json.dump(transcription.model_dump(), f, ensure_ascii=False, indent=2)
    
    print("Transcrição salva em temp/transcricao.json!")

if __name__ == "__main__":
    extrair_audio_e_transcrever()