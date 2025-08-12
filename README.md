# ROBOVERSE - Automated Futuristic Shorts Creator

Este projeto cria vídeos curtos (estilo TikTok/YouTube Shorts) usando agentes no formato Google ADK.

## Estrutura
- **agents/** → Contém os agentes (ideias, imagens, vídeos, upload).
- **assets/** → Armazena imagens, fundos, áudios.
- **scripts/** → Scripts utilitários e execução.

## Pipeline
1. **idea_agent** → Gera título, roteiro e tags.
2. **image_agent** → Gera thumbnail e imagens.
3. **video_agent** → Monta o vídeo com ffmpeg.
4. **uploader_youtube** → Sobe no YouTube automaticamente.
5. **orchestrator** → Coordena todo o fluxo.

## Instalação
```bash
pip install -r requirements.txt
```

## Uso
```bash
python scripts/run_pipeline.py
```
