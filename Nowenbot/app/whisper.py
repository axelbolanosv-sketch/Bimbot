# Stub para Whisper: agrega STT real cuando quieras
from .key_manager import get_api_key
# from openai import OpenAI

def transcribe_audio(file_path: str) -> str:
    api_key = get_api_key()
    if not api_key:
        return "[stub] Falta API key. Configúrala en Ayuda > Configurar API key."
    # client = OpenAI(api_key=api_key)
    # with open(file_path,'rb') as f:
    #     resp = client.audio.transcriptions.create(model='whisper-1', file=f)
    #     return resp.text
    return "[stub] Implementa transcripción con Whisper aquí."
