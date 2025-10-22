import sys, subprocess, importlib, traceback, os, platform

LOGFILE = "error.log"

PKG_MAP = {
    "PySide6": "PySide6==6.10.0",
    "openai": "openai==1.51.0",
    "keyring": "keyring==25.5.0",
    "numpy": "numpy==2.1.2",
    "requests": "requests==2.32.3",
    "httpx": "httpx==0.27.2",  # 👈 pin para evitar el bug de 'proxies'
}

def ensure_packages():
    for mod, spec in PKG_MAP.items():
        try:
            importlib.import_module(mod)
        except Exception:
            print(f"[setup] Instalando dependencia faltante: {spec}")
            subprocess.check_call([sys.executable, "-m", "pip", "install", spec])

def run():
    try:
        major, minor = sys.version_info[:2]
        if major < 3 or (major == 3 and minor < 11):
            print("⚠️ Se recomienda Python 3.11 o 3.13 para mejor compatibilidad.")
        ensure_packages()
        from app.run import start_app
        start_app()
    except Exception as e:
        with open(LOGFILE, "a", encoding="utf-8") as f:
            f.write("=== ERROR ===\n")
            f.write(str(e)+"\n")
            f.write(traceback.format_exc()+"\n")
        print("❌ Ocurrió un error. Revisa 'error.log' para detalles.")
        input("Presiona Enter para cerrar...")

if __name__ == "__main__":
    run()
