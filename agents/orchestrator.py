from agents.idea_agent import run_idea_agent
from agents.image_agent import generate_images
from agents.video_agent import create_video
from agents.uploader_youtube import upload_to_youtube

def run_pipeline():
    print("[orchestrator] Iniciando pipeline...")
    idea = run_idea_agent()
    print("[orchestrator] Ideia gerada:", idea)

    assets = generate_images()
    print("[orchestrator] Imagens geradas:", assets)

    video_path = create_video(assets["background"], assets["robot"], "assets/audio/sample_audio.mp3")
    print("[orchestrator] Vídeo criado:", video_path)

    upload_to_youtube(video_path, "Título Exemplo", "Descrição exemplo")
    print("[orchestrator] Pipeline concluído.")

if __name__ == "__main__":
    run_pipeline()
