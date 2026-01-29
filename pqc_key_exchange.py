# pqc_key_exchange.py
import hashlib

# Simulated PQC shared secret (same on both sides)
PQC_SHARED_SEED = b"ML-KEM-512-SIMULATED-SHARED-SECRET"

def pqc_handshake():
    """
    Simulated Post-Quantum Key Exchange (ML-KEM-512 model)
    Both device and server derive the SAME session key
    """
    session_key = hashlib.sha256(PQC_SHARED_SEED).digest()
    return session_key
