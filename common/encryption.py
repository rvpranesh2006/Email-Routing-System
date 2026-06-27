import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

FERNET_KEY = os.getenv("FERNET_KEY")

if not FERNET_KEY:
    raise Exception("FERNET_KEY not set")

cipher = Fernet(FERNET_KEY.encode())


def encrypt_message(message: str) -> bytes:
    return cipher.encrypt(message.encode())


def decrypt_message(token: bytes) -> str:
    return cipher.decrypt(token).decode()