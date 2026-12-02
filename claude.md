# PROJETO: Canal Dark de Futebol (Shorts / Reels / TikTok)

## 1. Objetivo e Nicho
- Criar vídeos verticais curtos (9:16, 1080x1920, 30 a 65 segundos) focados nos clubes de maior engajamento do Brasil: **Flamengo, Corinthians e Palmeiras** (repercussões da rodada, mercado da bola e estatísticas).
- Operar em duas frentes:
  1. **Modo Cortes:** Recorte inteligente de coletivas, debates e entrevistas pós-jogo.
  2. **Modo Narrado (100% IA):** Roteiros dinâmicos baseados em notícias/estatísticas do dia, narrados via `edge-tts` sobre clipes visuais curtos.

## 2. Restrições de Hardware e Arquitetura (CRÍTICO)
- **Máquina:** Notebook Dell com Intel Core i7-8665U e **8 GB de RAM**.
- **Regra de Ouro:** NUNCA usar bibliotecas pesadas em memória (ex: MoviePy, Whisper local).
- **Stack Obrigatória (Leve / CLI):** `yt-dlp`, Groq API (`whisper-large-v3`), `edge-tts` e `FFmpeg` (via subprocesso Python com `-threads 2` e `-preset veryfast`).

## 3. Estrutura de Diretórios (`C:\CanalFutebol`)
- `/assets`: Vídeos de apoio livres de direitos (estádios, torcida, bola rolando).
- `/temp`: Arquivos brutos baixados (`bruto.mp4`), áudios temporários e transcrições `.json`/`.srt`.
- `/output`: Vídeos finais prontos para postagem (`YYYY-MM-DD_clube_titulo.mp4`) + arquivo `postagem.txt`.
- `config.json`: Arquivo de controle lido pelo script Python para executar cortes ou narrações.
- `gerar_video.py`: Motor principal em Python que chama o FFmpeg.

## 4. Padrão Editorial e Retenção
- **Gancho (0 a 3s):** Começar com pergunta provocativa, dado estatístico forte ou frase polêmica.
- **Legendas:** Arquivo `.ass` centralizado, fonte Impact ou Arial Black, contorno preto grosso, destaque em amarelo (`&H0000FFFF&`) nas palavras-chave.
- **CTA Final (últimos 3s):** Pergunta direta para gerar debate nos comentários.