import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables desde .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Inicializar cliente
client = OpenAI(api_key=api_key)

def get_story(prompt: str) -> str:
    """
    Función que consume el modelo y devuelve una historia.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Eres un narrador de cuentos infantiles."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
