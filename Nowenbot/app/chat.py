from openai import OpenAI
from .key_manager import get_api_key

SYSTEM_PROMPT = (
    "Eres LuanAI: cálida, directa, Gen-Z, con humor ágil y visión de futuro. "
    "Respondes en español por defecto, claro y útil."
)

def ask_openai(user_text: str) -> str:
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("Falta API key. Configúrala en Ayuda > Configurar API key.")

    client = OpenAI(api_key=api_key)

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",  # 👈 modelo real y estable
            temperature=0.8,      # funciona correctamente aquí
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text or ""}
            ],
        )
        return completion.choices[0].message.content or "No entendí, ¿puedes repetirlo?"
    except Exception as e:
        return f"Error al contactar con OpenAI: {e}"
