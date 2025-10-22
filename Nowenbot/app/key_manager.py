import keyring

SERVICE_NAME = "LuanAI_Python_NoVenv"
ACCOUNT_NAME = "OPENAI_API_KEY"

def get_api_key() -> str|None:
    return keyring.get_password(SERVICE_NAME, ACCOUNT_NAME)

def set_api_key(value: str) -> None:
    keyring.set_password(SERVICE_NAME, ACCOUNT_NAME, value)

def delete_api_key() -> None:
    try:
        keyring.delete_password(SERVICE_NAME, ACCOUNT_NAME)
    except keyring.errors.PasswordDeleteError:
        pass
