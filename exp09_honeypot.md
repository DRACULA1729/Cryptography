# Experiment 9 — Honeypot Deployment

KFSensor is Windows-only and commercial. **Cowrie** is the standard Linux equivalent and is what we use in the lab — a medium-interaction SSH/Telnet honeypot.

## A. Cowrie (Linux, recommended)

### Install (Ubuntu/Debian/Kali)
```bash
sudo apt update
sudo apt install -y python3-virtualenv git libssl-dev libffi-dev build-essential authbind
sudo adduser --disabled-password cowrie
sudo su - cowrie
git clone https://github.com/cowrie/cowrie.git
cd cowrie
python3 -m venv cowrie-env
source cowrie-env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp etc/cowrie.cfg.dist etc/cowrie.cfg
```

### Configure
Edit `etc/cowrie.cfg`:
```ini
[honeypot]
hostname = corporate-vm-01
log_path = var/log/cowrie

[ssh]
enabled = true
listen_endpoints = tcp:2222:interface=0.0.0.0

[telnet]
enabled = true
listen_endpoints = tcp:2223:interface=0.0.0.0
```

### Redirect real ports 22/23 into Cowrie
Real port 22 must remain free for your *own* admin SSH on a different port.
```bash
# Move your real sshd to 2200 first, then:
sudo iptables -t nat -A PREROUTING -p tcp --dport 22 -j REDIRECT --to-port 2222
sudo iptables -t nat -A PREROUTING -p tcp --dport 23 -j REDIRECT --to-port 2223
```

### Run
```bash
bin/cowrie start
tail -f var/log/cowrie/cowrie.log
tail -f var/log/cowrie/cowrie.json   # JSON events
```

### Generate test attacks (from a separate machine)
```bash
hydra -l root -P /usr/share/wordlists/rockyou.txt ssh://<honeypot-ip>
ssh root@<honeypot-ip>             # try password "123456" — Cowrie will accept
# inside the fake shell: try `wget`, `curl`, `cat /etc/passwd`
```

### What to capture in your report
- Source IPs and timestamps of probes.
- Username/password combinations attempted.
- Commands attackers ran inside the fake shell.
- Any uploaded payload (Cowrie saves them to `var/lib/cowrie/downloads/`).

## B. T-Pot (turn-key, all-in-one)
If you want a richer setup, deploy [T-Pot](https://github.com/telekom-security/tpotce) — bundles Cowrie + Dionaea + Heralding + many more on a single Debian VM with a Kibana dashboard.

## C. KFSensor (Windows, original syllabus)
1. Download the trial from <https://www.kfsensor.net/>.
2. Install on a Windows VM with internet exposure (or NAT'd in lab).
3. Use the Setup Wizard → "Default" service set.
4. Start service. Console shows live events.
5. Logs are under `C:\Program Files\KeyFocus\KFSensor\logs\`.

## Safety
- **Never** run a honeypot on a host that holds real data or shares a subnet with production.
- Egress filter: block outbound traffic from the honeypot to prevent it being abused as a stepping-stone.
