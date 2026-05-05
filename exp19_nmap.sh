#!/usr/bin/env bash
# Experiment 19: Extended Nmap port scanning (UDP, OS detection, NSE scripts).
# Run only against authorized targets.

set -euo pipefail
TARGET="${1:-192.168.56.10}"

echo "=== 1. UDP scan of common ports (slow, needs root) ==="
sudo nmap -sU -p 53,67,68,69,123,137,138,161,500,1900,5353 "$TARGET"

echo
echo "=== 2. Combined TCP SYN + UDP + version + OS detection ==="
sudo nmap -sS -sU -A -T4 -p T:1-1024,U:53,123,161 "$TARGET"

echo
echo "=== 3. Skip host discovery (target may not respond to ping) ==="
nmap -Pn "$TARGET"

echo
echo "=== 4. NSE: default safe scripts ==="
nmap -sC "$TARGET"

echo
echo "=== 5. NSE: vulnerability scripts ==="
nmap --script vuln "$TARGET"

echo
echo "=== 6. NSE: HTTP enumeration ==="
nmap -p 80,443 --script "http-title,http-headers,http-enum,ssl-enum-ciphers" "$TARGET"

echo
echo "=== 7. Timing templates (T0..T5) ==="
nmap -T0 "$TARGET"   # paranoid (slowest, evades IDS)
nmap -T4 "$TARGET"   # aggressive (typical)
nmap -T5 "$TARGET"   # insane (fastest, drops accuracy)

echo
echo "=== 8. Decoy scanning (obfuscate source) ==="
sudo nmap -D RND:5 "$TARGET"

echo
echo "=== 9. Scan an entire subnet ==="
nmap -sn 192.168.56.0/24    # ping sweep / live host discovery
