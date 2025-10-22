from PySide6.QtWidgets import QInputDialog, QMessageBox
from .key_manager import get_api_key, set_api_key

def prompt_api_key(parent=None):
    text, ok = QInputDialog.getText(parent, "Configurar API key", "Pega tu OPENAI_API_KEY:")
    if ok and text.strip():
        set_api_key(text.strip())
        QMessageBox.information(parent, "OK", "API key guardada.")
        return text.strip()
    return None

def require_api_key(parent=None):
    key = get_api_key()
    if not key:
        key = prompt_api_key(parent)
        if not key:
            raise RuntimeError("Necesitas configurar la API key para continuar.")
    return key
