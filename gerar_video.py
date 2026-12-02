import os
import json
import asyncio
import subprocess
import edge_tts

async def gerar_narracao(texto, arquivo_audio, voz="pt-BR-AntonioNeural"):
    communicate = edge_tts.Communicate(texto, voz, rate="+10%")
    await communicate.save(arquivo_audio)

def processar_corte(item):
    entrada = item["entrada"]
    inicio = item["inicio"]
    fim = item["fim"]
    legenda = item["legenda"].replace("\\", "/").replace(":", "\\:")
    saida = os.path.join("output", item["saida"])

    filtro = (
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,boxblur=20:5[bg];"
        "[0:v]scale=1080:-2[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2,"
        f"ass='{legenda}'"
    )

    cmd = [
        "ffmpeg", "-y",
        "-ss", inicio, "-to", fim,
        "-i", entrada,
        "-filter_complex", filtro,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-c:a", "aac", "-b:a", "128k",
        "-threads", "2",
        saida
    ]
    subprocess.run(cmd, check=True)

def processar_narrado(item):
    texto = item["roteiro"]
    video_fundo = item["video_fundo"]
    legenda = item["legenda"].replace("\\", "/").replace(":", "\\:")
    audio_temp = "temp/narracao.mp3"
    saida = os.path.join("output", item["saida"])

    asyncio.run(gerar_narracao(texto, audio_temp, item.get("voz", "pt-BR-AntonioNeural")))

    filtro = (
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,"
        f"crop=1080:1920,ass='{legenda}'"
    )

    cmd = [
        "ffmpeg", "-y",
        "-stream_loop", "-1", "-i", video_fundo,
        "-i", audio_temp,
        "-filter_complex", filtro,
        "-map", "0:v:0", "-map", "1:a:0",
        "-shortest",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-c:a", "aac", "-b:a", "128k",
        "-threads", "2",
        saida
    ]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    for corte in config.get("cortes", []):
        print(f"Gerando corte: {corte['saida']}...")
        processar_corte(corte)

    for narrado in config.get("narrados", []):
        print(f"Gerando vídeo narrado: {narrado['saida']}...")
        processar_narrado(narrado)

    print("Todos os vídeos foram gerados na pasta /output!")