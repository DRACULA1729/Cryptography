# Experiment 12 — Snort IDS

## Install (Snort 2.9.x on Ubuntu)

```bash
sudo apt update
sudo apt install -y snort
# Enter your home network when prompted, e.g. 192.168.1.0/24
```

## Verify

```bash
snort -V
```

## Configuration files
- `/etc/snort/snort.conf` — main config.
- `/etc/snort/rules/local.rules` — your custom rules.
- `/var/log/snort/` — alerts and pcaps.

Set HOME_NET in `snort.conf`:
```
ipvar HOME_NET 192.168.1.0/24
ipvar EXTERNAL_NET !$HOME_NET
```

## Sample custom rules — append to `/etc/snort/rules/local.rules`

```
# Detect any ICMP echo request hitting our network.
alert icmp any any -> $HOME_NET any (msg:"ICMP Ping detected"; sid:1000001; rev:1;)

# Nmap SYN scan: many SYNs to many ports from one source.
alert tcp any any -> $HOME_NET any (msg:"Possible TCP SYN scan"; flags:S; \
    detection_filter:track by_src, count 20, seconds 3; sid:1000002; rev:1;)

# HTTP traffic containing the word "passwd" (toy DLP rule).
alert tcp any any -> $HOME_NET 80 (msg:"HTTP request mentions passwd"; \
    content:"passwd"; http_uri; sid:1000003; rev:1;)

# Suspicious user-agent.
alert tcp any any -> $HOME_NET 80 (msg:"sqlmap user-agent"; \
    content:"User-Agent|3a 20|sqlmap"; http_header; sid:1000004; rev:1;)
```

Activate the rule file (already included by default in `snort.conf` as
`include $RULE_PATH/local.rules`).

## Run Snort

Test mode (validate config):
```bash
sudo snort -T -c /etc/snort/snort.conf -i eth0
```

IDS mode with console alerts:
```bash
sudo snort -A console -q -c /etc/snort/snort.conf -i eth0
```

Daemon mode, log to /var/log/snort:
```bash
sudo snort -A fast -D -c /etc/snort/snort.conf -i eth0 -l /var/log/snort
```

## Generate matching traffic (from another host)

```bash
ping <snort-host>                                   # triggers ICMP rule
nmap -sS -p 1-1000 <snort-host>                     # triggers SYN scan rule
curl http://<snort-host>/etc/passwd                 # triggers passwd rule
sqlmap -u http://<snort-host>/whatever              # triggers sqlmap UA rule
```

## Inspect alerts

```bash
sudo tail -f /var/log/snort/alert
```

A typical entry:
```
[**] [1:1000002:1] Possible TCP SYN scan [**]
[Priority: 0]
01/15-12:34:56.789012 192.168.1.50:53412 -> 192.168.1.10:22
TCP TTL:64 TOS:0x0 ID:54321 IpLen:20 DgmLen:40
******S* Seq: 0xABCDE  Ack: 0x0  Win: 0xFFFF  TcpLen: 20
```

## Snort 3 note
Snort 3 uses a Lua-based config (`snort.lua`) and slightly different rule paths,
but rule syntax is largely compatible. Run with:
```bash
sudo snort -c /etc/snort/snort.lua -R /etc/snort/rules/local.rules -i eth0 -A alert_fast
```

## Discussion points for your report
- Signature vs anomaly detection.
- False-positive tuning (e.g. ping rule fires constantly).
- Snort vs Suricata vs Zeek.
- Pairing Snort with a SIEM (e.g. ELK / Splunk) via the `unified2` output.
