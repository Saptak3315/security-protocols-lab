import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def xor_bytes(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))

# 1. Server generates a strong 256-bit secret key
secret_key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(secret_key)

# 2. BUG: Developer hardcodes or accidentally reuses the same 12-byte nonce
reused_nonce = os.urandom(12)

# Two secret messages sent over the network (same length for clean XOR demonstration)
msg1 = b"TRANSFER $5000 TO ACCOUNT 112233"
msg2 = b"APPROVE ADMIN ACCESS FOR USER 99"

# Encrypt both messages (AESGCM appends a 16-byte authentication tag at the end)
ct1_full = aesgcm.encrypt(reused_nonce, msg1, associated_data=None)
ct2_full = aesgcm.encrypt(reused_nonce, msg2, associated_data=None)

# Strip the trailing 16-byte GCM tag to isolate the raw ciphertext
ct1 = ct1_full[:-16]
ct2 = ct2_full[:-16]

print(f"Ciphertext 1 (hex): {ct1.hex()}")
print(f"Ciphertext 2 (hex): {ct2.hex()}\n")

# --- ATTACKER VIEW (Knows ONLY ct1 and ct2, does NOT have secret_key) ---

# Step A: XOR the two ciphertexts -> cancels out the keystream completely!
p1_xor_p2 = xor_bytes(ct1, ct2)
print(f"Recovered (P1 XOR P2) in hex: {p1_xor_p2.hex()}\n")

# Step B: Crib-dragging (guessing a common word like "TRANSFER " at index 0)
crib = b"TRANSFER "
guessed_p2_prefix = xor_bytes(p1_xor_p2[:len(crib)], crib)
print(f"If P1 starts with {crib!r}, then P2 starts with: {guessed_p2_prefix!r}")

# Step C: Once P2 is known (or leaked), P1 is immediately exposed
recovered_msg1 = xor_bytes(p1_xor_p2, msg2)
print(f"Full recovered Message 1: {recovered_msg1.decode()}")