import subprocess

def create_video(background, robot, audio, output="output.mp4"):
    print("[video_agent] Criando vídeo com ffmpeg...")
    cmd = [
        "ffmpeg", "-y", "-loop", "1", "-i", background,
        "-i", audio,
        "-c:v", "libx264", "-t", "5", "-pix_fmt", "yuv420p", output
    ]
    subprocess.run(cmd, check=True)
    return output
