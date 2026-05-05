# Experiment 21 — OpenVAS / Greenbone (GVM)

OpenVAS is now part of **Greenbone Community Edition (GVM)**.

## Install on Kali

```bash
sudo apt update
sudo apt install -y gvm
sudo gvm-setup            # downloads NVT feed (long: 30–60 min)
sudo gvm-check-setup      # diagnostics — fix any reported issue
sudo gvm-start
```

The setup will print a one-time admin password. Save it.

## Reset / change password
```bash
sudo runuser -u _gvm -- gvmd --user=admin --new-password='LabPass!23'
```

## Open the web UI
Browse to <https://127.0.0.1:9392> and accept the self-signed cert.

## Walkthrough — full scan

1. **Scans → Targets → New Target**
   - Name: `Lab-Host`
   - Hosts: `192.168.56.10` (a Metasploitable VM works well)
   - Port List: `All IANA assigned TCP and UDP`
   - Save.

2. **Scans → Tasks → New Task**
   - Name: `Lab Full and Fast`
   - Scan Targets: `Lab-Host`
   - Scan Config: `Full and fast`
   - Save.

3. Click the *play* icon to start. Refresh — status moves through
   `Requested → Queued → Running → Done`.

4. **Scans → Reports** → click your task → click the report.
   Filter by severity (High/Medium/Low/Info).

5. **Export**: PDF, CSV, XML, or HTML from the report page's download menu.

## CLI alternative — gvm-cli

```bash
sudo apt install -y gvm-tools

# Get the scan-config and port-list IDs:
gvm-cli --gmp-username admin --gmp-password 'LabPass!23' \
  socket --xml '<get_configs/>'

# Create target:
gvm-cli ... socket --xml '
<create_target>
  <name>Lab-Host</name>
  <hosts>192.168.56.10</hosts>
  <port_list id="33d0cd82-57c6-11e1-8ed1-406186ea4fc5"/>
</create_target>'

# Create + start task: (use IDs from above)
```

## Validating the scanner

Stand up the **Metasploitable 2** VM (intentionally vulnerable) and scan it.
You should see ≥30 high-severity findings — outdated Samba, vsftpd backdoor,
Distccd RCE, etc. This makes a great deliverable for the report.

## Discussion points
- NVT feeds (Greenbone Community Feed vs Enterprise Feed).
- Authenticated vs unauthenticated scans (huge difference in coverage).
- Scan policy choices: Full and Fast vs Discovery vs System Discovery.
- How OpenVAS rates severity (CVSS) and what to ignore (Info-level).
- Patch verification by re-scanning after remediation.
