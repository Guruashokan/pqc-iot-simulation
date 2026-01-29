# device.py
import socket
import random
import time
from pqc_key_exchange import pqc_handshake
from crypto_utils import create_cipher

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9090

session_key = pqc_handshake()
cipher = create_cipher(session_key)

while True:
    distance = random.randint(20, 200)
    data = f"D:{distance}"

    encrypted = cipher.encrypt(data.encode())

    s = socket.socket()
    s.connect((SERVER_IP, SERVER_PORT))
    s.send(encrypted)
    s.close()

    print("Sent PQC encrypted:", encrypted)
    time.sleep(2)
