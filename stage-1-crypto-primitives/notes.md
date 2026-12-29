# Stage 1.1: TLS 1.3 & X.509 Certificates

## What a TLS Handshake Does (In Order)

1. **Key Agreement (`X25519`):** Client and server create a temporary shared secret over a public network without sending the secret itself.
2. **Identity Verification (`X.509` Certificate):** Server presents a digital ID card (`subject`, `issuer`, `notBefore`/`notAfter`) signed by a trusted Certificate Authority (e.g., Sectigo).
3. **Proof of Ownership (`ECDSA` + `SHA256`):** Server signs the handshake with its private key to prove it actually owns the certificate.
4. **Encrypted Channel (`AES-128-GCM` / `AES-256-GCM`):** Both sides lock all application traffic using the shared secret, ensuring confidentiality and tamper detection.

## Useful Commands

- Check handshake summary:

  `openssl s_client -connect github.com:443 -tls1_3 -brief </dev/null`

- Inspect certificate subject, issuer, and expiration dates:

  `openssl s_client -connect github.com:443 </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates`

## Stage 1.2: AES-GCM Nonce Reuse Attack

### Why It Breaks

- AES-GCM encryption uses a counter-mode keystream: `Ciphertext = Plaintext XOR Keystream(Key, Nonce)`.
- Reusing the same `(Key, Nonce)` pair reuses the keystream.
- XORing two ciphertexts cancels the keystream:
  `C1 XOR C2 = P1 XOR P2`
- An attacker can use **crib-dragging** (guessing likely words or headers) to infer plaintexts without knowing the secret key.

### Real-World Fix

- Never reuse a `(Key, Nonce)` pair.
- Use a strict packet counter (as in TLS 1.3 and WireGuard) and automatic key rotation.

### Script

- `aes_gcm_nonce_reuse.py` — demonstrates recovering a plaintext from `C1 XOR C2` using a known crib.
