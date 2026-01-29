import os
from cryptography.fernet import Fernet

KEY = os.environ.get("FERNET_KEY")

if KEY is None:
    KEY = Fernet.generate_key()
    print("Using temporary key")

cipher = Fernet(KEY)
