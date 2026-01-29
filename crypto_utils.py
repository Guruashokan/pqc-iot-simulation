# crypto_utils.py
from cryptography.fernet import Fernet
import base64

def create_cipher(raw_key: bytes) -> Fernet:
    key = base64.urlsafe_b64encode(raw_key[:32])
    return Fernet(key)
