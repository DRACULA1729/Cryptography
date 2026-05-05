# HTCS 801 Lab — Code Implementations

Reference implementations for each experiment in [../HTCS-801-Lab-Manual.md](../HTCS-801-Lab-Manual.md).

## Setup

A `venv/` exists in the parent directory. Activate it and install the dependencies needed by a few experiments:

```bash
cd ".."
source venv/bin/activate
pip install pycryptodome cryptography numpy scipy
```

Pure-stdlib experiments (1, 3, 4, 5, 6, 13, 14, 16, 17) need no extra packages.

## Running

Each Python script is self-contained and demonstrates the algorithm with sample inputs when run directly:

```bash
python exp01_classical_ciphers.py
python exp03_rsa.py
# ...
```

Shell scripts (gnupg, nmap, netcat, sqlmap, wireless) are reference command sequences — read them first, then run individual commands. Markdown files for honeypot, rootkit, snort, openvas, dvwa, sqli and xss are setup/walkthrough guides.

## Index

| #  | File                                                                       | Type     |
|----|----------------------------------------------------------------------------|----------|
| 1  | [exp01_classical_ciphers.py](exp01_classical_ciphers.py)                   | Python   |
| 2  | [exp02_des.py](exp02_des.py)                                               | Python   |
| 3  | [exp03_rsa.py](exp03_rsa.py)                                               | Python   |
| 4  | [exp04_diffie_hellman.py](exp04_diffie_hellman.py)                         | Python   |
| 5  | [exp05_md5.py](exp05_md5.py)                                               | Python   |
| 6  | [exp06_sha.py](exp06_sha.py)                                               | Python   |
| 7  | [exp07_dsa.py](exp07_dsa.py)                                               | Python   |
| 8  | [exp08_gnupg.sh](exp08_gnupg.sh)                                           | Shell    |
| 9  | [exp09_honeypot.md](exp09_honeypot.md)                                     | Guide    |
| 10 | [exp10_rootkit.md](exp10_rootkit.md)                                       | Guide    |
| 11 | [exp11_wireless.sh](exp11_wireless.sh)                                     | Shell    |
| 12 | [exp12_snort.md](exp12_snort.md)                                           | Guide    |
| 13 | [exp13_huffman.py](exp13_huffman.py)                                       | Python   |
| 14 | [exp14_arithmetic_coding.py](exp14_arithmetic_coding.py)                   | Python   |
| 15 | [exp15_dct.py](exp15_dct.py)                                               | Python   |
| 16 | [exp16_crt.py](exp16_crt.py)                                               | Python   |
| 17 | [exp17_caesar.py](exp17_caesar.py)                                         | Python   |
| 18 | [exp18_nmap_tcp.sh](exp18_nmap_tcp.sh)                                     | Shell    |
| 19 | [exp19_nmap.sh](exp19_nmap.sh)                                             | Shell    |
| 20 | [exp20_netcat.sh](exp20_netcat.sh)                                         | Shell    |
| 21 | [exp21_openvas.md](exp21_openvas.md)                                       | Guide    |
| 22 | [exp22_dvwa.md](exp22_dvwa.md)                                             | Guide    |
| 23 | [exp23_sqli.md](exp23_sqli.md)                                             | Guide    |
| 24 | [exp24_xss.md](exp24_xss.md)                                               | Guide    |
| 25 | [exp25_sqlmap.sh](exp25_sqlmap.sh)                                         | Shell    |
