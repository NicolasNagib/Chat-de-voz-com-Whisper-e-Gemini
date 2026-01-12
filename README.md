# Gemini 2.5 Voice Assistant with Whisper

---

Um assistente de voz inteligente que combina o poder do **OpenAI Whisper** para transcrição de alta fidelidade com o modelo multimodal **Gemini 2.5 Flash** da Google. O sistema é capaz de ouvir, processar intenções complexas e responder por voz em português.

## Funcionalidades

* **Transcrição de Alta Precisão**: Utiliza o Whisper (modelo `base`) para entender falas mesmo em ambientes com ruído ou sotaques carregados.
* **Cérebro Multimodal**: Equipado com o **Gemini 2.5 Flash**, aproveitando os limites de taxa de até **5 RPM (Requisições por Minuto)** no plano gratuito.
* **Memória de Contexto**: Mantém o histórico da conversa através da API de Chat nativa do Gemini.
* **Feedback por Voz**: Respostas convertidas em fala natural via **gTTS**.
* **Gerenciamento de Quotas**: Sistema de delay automático para respeitar os limites de uso da API Key.

## Tecnologias Utilizadas

* **Python 3.10+**
* **Google GenAI SDK**: Acesso ao modelo Gemini 2.5 Flash.
* **OpenAI Whisper**: Para o motor de Speech-to-Text.
* **SpeechRecognition**: Captura de áudio do microfone.
* **Pygame**: Reprodução de áudio das respostas.
* **FFmpeg**: Processamento de arquivos de áudio.

## Como Rodar

1. **Instale o FFmpeg**:
Necessário para o Whisper processar o áudio.
```bash
winget install ffmpeg

```


2. **Instale as dependências**:
```bash
pip install google-genai openai-whisper gTTS pygame speechrecognition torch

```


3. **Configure sua API Key**:
Crie um arquivo `.env` na raiz do projeto:
```env
API_KEY=SUA_CHAVE_AQUI

```


4. **Execute o Assistente**:
```bash
python assistente.py

```



## Observações de Uso

O projeto foi configurado especificamente para respeitar os limites de faturamento e taxa da conta gratuita do Google AI Studio vistos em Janeiro de 2026:

* **Modelo**: `gemini-2.5-flash`.
* **RPM**: 5 (máximo de 5 perguntas por minuto).
* **RPD**: 20 (limite diário de 20 requisições).

---