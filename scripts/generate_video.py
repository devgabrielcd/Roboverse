import subprocess

def create_video_with_subtitles(script_file='video_script.txt', output_file='final_video.mp4'):
    # Lê as linhas do roteiro
    with open(script_file, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]

    # Cria um arquivo de legendas no formato ASS, que o ffmpeg entende bem
    ass_lines = [
        "[Script Info]",
        "Title: Video Script",
        "ScriptType: v4.00+",
        "Collisions: Normal",
        "PlayResX: 1280",
        "PlayResY: 720",
        "Timer: 100.0000",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, " \
        "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Default,Arial,48,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,2,0,2,30,30,30,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    # Cada linha do roteiro terá 5 segundos, numa sequência linear
    def seconds_to_ass_time(seconds):
        h = seconds // 3600
        m = (seconds % 3600) // 60
        s = seconds % 60
        cs = int((seconds - int(seconds)) * 100)
        return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"

    for i, line in enumerate(lines):
        start = i * 5
        end = (i + 1) * 5
        ass_lines.append(
            f"Dialogue: 0,{seconds_to_ass_time(start)},{seconds_to_ass_time(end)},Default,,0,0,0,,{line}"
        )

    # Salva arquivo ASS
    ass_file = "subtitles.ass"
    with open(ass_file, 'w', encoding='utf-8') as f:
        f.write("\n".join(ass_lines))

    # Comando ffmpeg para criar vídeo preto + legenda com o arquivo ass
    # -t duração total = num linhas * 5 segundos
    total_duration = len(lines) * 5

    cmd = [
        "ffmpeg",
        "-f", "lavfi",
        "-i", f"color=c=black:s=1280x720:d={total_duration}",
        "-vf", f"ass={ass_file}",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        output_file,
        "-y"  # overwrite output file if exists
    ]

    print("Executando ffmpeg para gerar o vídeo...")
    subprocess.run(cmd, check=True)
    print(f"Vídeo gerado com sucesso: {output_file}")


if __name__ == "__main__":
    create_video_with_subtitles()
