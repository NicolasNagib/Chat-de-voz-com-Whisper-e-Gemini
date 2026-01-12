import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("API_KEY"))

# Aqui usamos a versão estável da biblioteca anterior
model = genai.GenerativeModel('gemini-1.5-flash')

try:
    response = model.generate_content("Olá, você está funcionando?")
    print(response.text)
except Exception as e:
    print(f"Erro persistente: {e}")