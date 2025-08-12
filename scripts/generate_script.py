# scripts/generate_script.py

def generate_script():
    # Exemplo básico. Pode substituir por GPT API depois.
    return """Bem-vindo ao nosso canal! Hoje vamos falar sobre as 3 melhores dicas para produtividade.
1. Planeje seu dia.
2. Faça pausas regulares.
3. Use técnicas de Pomodoro.
Não esqueça de curtir e se inscrever!"""

if __name__ == "__main__":
    script = generate_script()
    with open("video_script.txt", "w", encoding="utf-8") as f:
        f.write(script)
    print("Roteiro criado no arquivo video_script.txt")
