#!/usr/bin/env bash
# Experiment 8: GnuPG — encrypt, decrypt, sign, verify.
#
# Read each block first; do NOT execute this script blindly. It is a
# reference of the commands you will run interactively.

set -euo pipefail

# 1. Generate a key pair (interactive, will prompt for name/email/passphrase).
gpg --full-generate-key
# Choose: (1) RSA and RSA, 4096 bits, expiry 1y, name "Lab User", email "lab@example.com"

# 2. List keys to find the key id (the long hex string after sec/pub).
gpg --list-keys
gpg --list-secret-keys

# 3. Export your public key (share this with others).
gpg --armor --export lab@example.com > pub_lab.asc

# 4. Import a recipient's public key.
gpg --import recipient_pub.asc

# 5. Encrypt a file FOR the recipient (only their private key can decrypt).
echo "Confidential lab notes." > message.txt
gpg --encrypt --armor --recipient recipient@example.com message.txt
# produces message.txt.asc

# 6. Decrypt (run as the recipient).
gpg --decrypt message.txt.asc > decrypted.txt
diff message.txt decrypted.txt && echo "roundtrip ok"

# 7. Sign a file (detached signature — common for releases).
gpg --output message.sig --detach-sign --armor message.txt

# 8. Verify a detached signature.
gpg --verify message.sig message.txt
# Expected: "Good signature from <Lab User>"

# 9. Sign AND encrypt in one step.
gpg --sign --encrypt --armor --recipient recipient@example.com message.txt

# 10. Symmetric (passphrase-only) encryption — useful for backups.
gpg --symmetric --cipher-algo AES256 backup.tar
# decrypt:
gpg --decrypt backup.tar.gpg > backup.tar

# 11. Tamper-detection demo: change one byte and re-verify.
# echo "x" >> message.txt
# gpg --verify message.sig message.txt   # -> "BAD signature"
