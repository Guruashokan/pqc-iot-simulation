# server.py
import socket
from pqc_key_exchange import pqc_handshake
from crypto_utils import create_cipher

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9090

session_key = pqc_handshake()
cipher = create_cipher(session_key)

s = socket.socket()
s.bind((SERVER_IP, SERVER_PORT))
s.listen(1)

print("PQC-secure server running on port", SERVER_PORT)

while True:
    conn, addr = s.accept()
    print("Connected:", addr)

    encrypted_data = conn.recv(1024)
    if encrypted_data:
        decrypted = cipher.decrypt(encrypted_data).decode()
        print("Decrypted (PQC):", decrypted)

    conn.close()
