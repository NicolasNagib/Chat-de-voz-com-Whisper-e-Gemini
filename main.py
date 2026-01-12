import os
import time
import pygame
import whisper
import warnings
import speech_recognition as sr
from gtts import gTTS
from google import genai
from dotenv import load_dotenv

# Configurações Iniciais
load_dotenv()
warnings.filterwarnings("ignore") # Oculta avisos de biblioteca do Whisper

# Inicialização dos Modelos
print("Carregando Whisper (Transcrição)...")
modelo_whisper = whisper.load_model("base") # O modelo 'base' é o melhor custo-benefício

print("Conectando ao Gemini 2.5 Flash...")
client = genai.Client(api_key=os.getenv("API_KEY"))
MODEL_ID = "gemini-2.5-flash" 

def falar(texto):
    """Gera voz estável via gTTS"""
    print(f"Gemini: {texto}")
    try:
        tts = gTTS(text=texto, lang='pt-br')
        filename = "resp.mp3"
        tts.save(filename)
        
        pygame.mixer.init()
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        pygame.mixer.quit()
        
        if os.path.exists(filename):
            os.remove(filename)
    except Exception as e:
        print(f"Erro na voz: {e}")

def ouvir_whisper():
    reconhecedor = sr.Recognizer()
    # Aumentamos a sensibilidade para captar vozes baixas
    reconhecedor.energy_threshold = 300 
    reconhecedor.dynamic_energy_threshold = True

    with sr.Microphone() as source:
        print("\n--- Pode falar! (Estou ouvindo) ---")
        # Reduzimos o tempo de ajuste para não perder o início da sua fala
        reconhecedor.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            # timeout: tempo esperando você começar a falar
            # phrase_time_limit: tempo máximo de cada frase
            audio_data = reconhecedor.listen(source, timeout=5, phrase_time_limit=10)
            
            print("Processando fala com Whisper...")
            # Salva com parâmetros específicos de WAV para evitar erro de cabeçalho
            wav_data = audio_data.get_wav_data(convert_rate=16000, convert_width=2)
            with open("mic_input.wav", "wb") as f:
                f.write(wav_data)
            
            # Transcreve especificando o idioma para acelerar e dar precisão
            result = modelo_whisper.transcribe("mic_input.wav", fp16=False, language="pt")
            texto = result['text'].strip()
            
            if os.path.exists("mic_input.wav"):
                os.remove("mic_input.wav")
                
            if len(texto) > 1: # Evita captar apenas "pontinhos" ou ruído
                print(f"Você: {texto}")
                return texto
            else:
                print("Áudio muito curto ou apenas ruído.")
                
        except sr.WaitTimeoutError:
            print("Nenhum som detectado (timeout).")
        except Exception as e:
            print(f"Erro técnico no microfone: {e}")
        return None
# Inicializa o chat para manter memória da conversa
chat = client.chats.create(model=MODEL_ID)
print("\n=== ASSISTENTE PRONTO! ===")

while True:
    pergunta = ouvir_whisper()
    
    if pergunta:
        if any(p in pergunta.lower() for p in ["sair", "tchau", "encerrar"]):
            falar("Até logo! Estarei aqui quando precisar.")
            break
            
        try:
            # Envia para o Gemini
            response = chat.send_message(pergunta)
            falar(response.text)
            
            # Respeitando sua quota de 5 RPM (Requisições por Minuto)
            print("Aguardando estabilização da quota (12s)...")
            time.sleep(12)
            
        except Exception as e:
            if "429" in str(e):
                print("Limite de mensagens atingido. Pausando por 30 segundos...")
                time.sleep(30)
            elif "503" in str(e):
                print("Servidor do Gemini sobrecarregado. Tentando novamente em breve...")
                time.sleep(10)
            else:
                print(f"Erro na API: {e}")