# 📥 Data ingestion and replay

Use a dedicated training instance. Import each file once with **Settings → Add Data → Upload**, index **main**, sourcetype **_json** and the exact filename below. Use **All time** for historical records. Select the specified host for foundation views. Leave metadata host at the lab default for rows marked optional. The source must match the base filename for the first eight views.

| File | Records | Host | View |
|---|---:|---|---|
| [ssh_logs_new.json](ssh_logs_new.json) | 1,200 | LinuxNew | [XML](../xml/ssh_dashboard.xml) |
| [apache_logs.json](apache_logs.json) | 2,000 | webserver | [XML](../xml/web_traffic_dashboard.xml) |
| [dns_logs.json](dns_logs.json) | 1,500 | DNSServer | [XML](../xml/dns_dashboard.xml) |
| [ftp_logs.json](ftp_logs.json) | 1,200 | FTPServer | [XML](../xml/ftp_dashboard.xml) |
| [smtp_logs.json](smtp_logs.json) | 1,000 | MailServer | [XML](../xml/smtp_dashboard.xml) |
| [dhcp_logs.json](dhcp_logs.json) | 800 | DHCPServer | [XML](../xml/dhcp_dashboard.xml) |
| [tunnel_logs.json](tunnel_logs.json) | 1,000 | TunnelSensor | [XML](../xml/tunnel_dashboard.xml) |
| [guardduty_findings.json](guardduty_findings.json) | 1,000 | AWSGuardDuty | [XML](../xml/guardduty_dashboard.xml) |
| [windows_logs.json](windows_logs.json) | 3,000 | optional | [XML](../xml/windows_dashboard.xml) |
| [firewall_logs.json](firewall_logs.json) | 5,000 | optional | [XML](../xml/firewall_dashboard.xml) |
| [sysmon_logs.json](sysmon_logs.json) | 10,000 | optional | [XML](../xml/sysmon_dashboard.xml) |
| [ad_logs.json](ad_logs.json) | 10,000 | optional | [XML](../xml/ad_dashboard.xml) |
| [powershell_logs.json](powershell_logs.json) | 10,000 | optional | [XML](../xml/powershell_dashboard.xml) |
| [vpn_logs.json](vpn_logs.json) | 10,000 | optional | [XML](../xml/vpn_dashboard.xml) |
| [edr_logs.json](edr_logs.json) | 10,000 | optional | [XML](../xml/edr_dashboard.xml) |
| [m365_logs.json](m365_logs.json) | 10,000 | optional | [XML](../xml/m365_dashboard.xml) |
| [cloudtrail_logs.json](cloudtrail_logs.json) | 10,000 | optional | [XML](../xml/cloudtrail_dashboard.xml) |
| [suricata_logs.json](suricata_logs.json) | 10,000 | optional | [XML](../xml/suricata_dashboard.xml) |
| [dlp_logs.json](dlp_logs.json) | 10,000 | optional | [XML](../xml/dlp_dashboard.xml) |

## Check timestamp extraction

Each log line is a JSON object with a UTC **ts** field. In preview, verify one object per event. For the independent Apache exercise, use **timestamp** with format `%d/%b/%Y:%H:%M:%S %z`. Foundation exercises use different historical days. Windows, firewall and the nine new feeds share **14 October 2026 UTC**. The normalized feeds model activity for training, with common fields for sensor, user, asset, action, location, risk and record ID. Their schemas differ from vendor exports. Country is a simulated label. Legacy addresses and URLs are exercise data. Avoid contacting them.

```spl
index=main sourcetype="_json" sensor=* record_id=*
| eval parsed=strptime(substr(ts,1,23)."+0000","%Y-%m-%dT%H:%M:%S.%3N%z")
| stats count dc(record_id) AS unique_ids count(eval(abs(_time-parsed)<1)) AS aligned by sensor
```

On an isolated instance with all nine generated feeds, each row should show 10,000 for all three counts. Duplicate records inflate risk scores. Correct timestamp extraction and isolate duplicate uploads before using alerts.

## Generate fresh fixtures

From the repository root, using Python 3.11+ with no additional packages, run the following commands separately as needed. Each writes a new directory outside the repository. No script sends data to Splunk.

```console
python scripts/generate.py ../soc-fresh
python scripts/generate.py ../soc-variant --seed 42
python scripts/replay.py ../soc-yesterday
python scripts/replay.py ../soc-rdp --window 13:20
```

The default seed reproduces the nine normalized files. A new seed varies background activity and can change record IDs. Replay preserves spacing across the eleven related sources and moves them to yesterday UTC. The eight standalone legacy exercises retain their original dates.

### Scheduled test with one bucket

1. Use an isolated lab. Set up WIN-02 before replay. Check that its schedule runs every five minutes, earliest `-10m@m` and latest `-5m@m`. Enable tracking only.
2. Just after a five-minute boundary, run the last command. The original 13:20–13:25 UTC events move into the most recently completed five-minute bucket. The script prints the next scheduled check in UTC.
3. Upload the replayed **windows_logs.json** before that check. Include **firewall_logs.json** to exercise SOC-01. Preserve filenames and parse event time from ts. If indexing misses the window, generate a fresh copy at the next boundary.
4. Review scheduled job results for **r.sen**. Disable test alerts after capture. For mail and endpoint correlation use `--window 09:00` with the m365, sysmon and powershell files.

[App setup](../splunk-app/README.md) · [Case queue](../investigations/README.md)
