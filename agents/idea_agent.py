from google.adk.agents import Agent

idea_agent = Agent(
    name="idea_generator",
    description="Gera título, roteiro curto e hashtags para vídeos do ROBOVERSE",
    instruction="Crie um título chamativo, roteiro de 40-50 segundos e hashtags para um vídeo futurista misturando robôs e cosmos."
)

def run_idea_agent():
    response = idea_agent.run("Gerar ideia para vídeo ROBOVERSE")
    return response
