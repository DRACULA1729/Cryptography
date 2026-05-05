#!/usr/bin/env bash
# Experiment 18: Nmap TCP port scanning.
# Run only against hosts you own or have explicit permission to scan.

set -euo pipefail
TARGET="${1:-scanme.nmap.org}"   # nmap.org runs scanme.nmap.org as a public test target

echo "=== 1. Default scan (1000 most common TCP ports) ==="
nmap "$TARGET"

echo
echo "=== 2. Verbose scan with reason ==="
nmap -v --reason "$TARGET"

echo
echo "=== 3. SYN scan (stealth, requires root) ==="
sudo nmap -sS -p- -T4 "$TARGET"

echo
echo "=== 4. TCP connect scan (no privileges needed) ==="
nmap -sT -p 1-1024 "$TARGET"

echo
echo "=== 5. Service & version detection ==="
nmap -sV "$TARGET"

echo
echo "=== 6. Aggressive scan (-A: -O -sV -sC --traceroute) ==="
sudo nmap -A "$TARGET"

echo
echo "=== 7. Save results in three formats ==="
sudo nmap -oA scan-report -sS -sV -O "$TARGET"
echo "Output files: scan-report.{nmap,gnmap,xml}"
