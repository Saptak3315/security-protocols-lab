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
