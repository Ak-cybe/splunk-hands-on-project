<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,19,24,30&height=200&section=header&text=Splunk%20SIEM%20-%20SOC%20Analyst%20Lab%202.0&fontSize=36&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=SSH%20%7C%20Web%20%7C%20DNS%20%7C%20FTP%20%7C%20SMTP%20%7C%20DHCP%20%7C%20Tunnel%20%7C%20AWS%20GuardDuty%20%7C%20Windows%20%7C%20Firewall&descSize=14&descAlignY=55&descColor=00F5FF" width="100%" />

<div align="center">

<img src="https://media.giphy.com/media/077i6AULCXc0FKTj9s/giphy.gif" width="100" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=32&duration=3000&pause=1000&color=00F5FF&center=true&vCenter=true&multiline=true&repeat=true&width=900&height=120&lines=%F0%9F%9B%A1%EF%B8%8F+Splunk+SIEM+%E2%80%94+SOC+Analyst+Lab;21+Dashboards+%7C+Threat+Detection+%7C+Cloud+Security" alt="Typing SVG" />

<img src="https://media.giphy.com/media/SWoSkN6DxTszqIKEqv/giphy.gif" alt="Coder GIF" width="400">

<br/>

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SIEM](https://img.shields.io/badge/SIEM-Dashboard-blue?style=for-the-badge)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![SSH](https://img.shields.io/badge/SSH-Brute_Force-green?style=for-the-badge)
![Apache](https://img.shields.io/badge/Apache-Web_Traffic-D22128?style=for-the-badge&logo=apache&logoColor=white)
![DNS](https://img.shields.io/badge/DNS-Log_Analysis-4FC3F7?style=for-the-badge)
![FTP](https://img.shields.io/badge/FTP-Log_Analysis-66BB6A?style=for-the-badge)
![SMTP](https://img.shields.io/badge/SMTP-Phishing_Detection-FF7043?style=for-the-badge)
![DHCP](https://img.shields.io/badge/DHCP-Rogue_Device-AB47BC?style=for-the-badge)
![Tunnel](https://img.shields.io/badge/Tunnel-Covert_Channel-FFA726?style=for-the-badge)
![AWS](https://img.shields.io/badge/AWS-GuardDuty-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-Event_Log-168CE0?style=for-the-badge)
![Firewall](https://img.shields.io/badge/Firewall-Log_Analysis-FF8C32?style=for-the-badge)
![Alerts](https://img.shields.io/badge/Scheduled_Alerts-33-CE4052?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)

**Investigate a suspicious session from VPN admission to Windows group membership, trace an invoice lure across three sensors, or examine file impact on a shared server. Each case includes a query, evidence and a response plan.**

<br/>

<img src="https://img.shields.io/badge/📊_Total_Events-107,700-00F5FF?style=for-the-badge" />
<img src="https://img.shields.io/badge/🖥️_Dashboards-21-FF6B6B?style=for-the-badge" />
<img src="https://img.shields.io/badge/📝_Lab_Guides-22-66BB6A?style=for-the-badge" />
<img src="https://img.shields.io/badge/☁️_Cloud-AWS_GuardDuty-FF9900?style=for-the-badge" />

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## 🚀 SOC Analyst Lab 2.0

[![Validate SOC lab](https://github.com/Ak-cybe/splunk-hands-on-project/actions/workflows/validate.yml/badge.svg)](https://github.com/Ak-cybe/splunk-hands-on-project/actions/workflows/validate.yml)
![Hunts](https://img.shields.io/badge/Threat_Hunts-51-168CE0)
![Reports](https://img.shields.io/badge/Incident_Reports-7-DC5647)
![Playbooks](https://img.shields.io/badge/Playbooks-10-008779)

[**Download Splunk app**](https://github.com/Ak-cybe/splunk-hands-on-project/raw/refs/heads/main/splunk-app/soc_analyst_lab-2.0.0.spl) · [Setup](splunk-app/README.md) · [19 datasets](data/README.md) · [Offline tests](tests/README.md)

![SOC Executive Overview — offline data preview](screenshots/executive-dashboard.png)

> **Start with a case** — At 13:22 UTC, r.sen signed in to RDS01 after 14 failures. A minute later the same session added a local administrator. [Investigate the evidence](investigations/README.md) or [review the report](incident-reports/INC-001.md).

| Explore | What you can practice |
|---|---|
| [7 incident reports](incident-reports/README.md) | Reconstruction, competing explanations and evidence gaps |
| [33 saved searches](detections/README.md) | 5 foundation rules, 27 feed-specific rules and one risk correlation |
| [51 threat hunts](threat-hunting/README.md) | Read-only SPL organized by data source |
| [10 response playbooks](playbooks/README.md) | Triage, approval, recovery and rollback |
| [ATT&CK catalog](mitre-attack/README.md) | 27 analytics mapped to 18 technique or sub-technique IDs |
| [Generate and replay](data/README.md) | Reproducible synthetic logs and scheduled alert exercises |

**Scope** — The executive view covers 90,000 normalized records. The 107,700 project total includes the ten foundation datasets. New dashboard previews and timeline cards are offline renderings of simulated data. Original screenshots illustrate earlier lab versions. Live Splunk validation is [pending](tests/README.md). No sample identifies a confirmed real-world incident.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="30"> What This Project Covers

This repository contains **21 Splunk SIEM dashboards**, each with a step-by-step lab guide, SPL queries, importable XML and sample data. The [alert lab](AUTOMATED_ALERT_RULES.md) connects Windows logons to firewall decisions. The two overview dashboards reuse data and lookups.

| # | Dashboard | Events | Key Skills | Guide |
|---|-----------|--------|-----------|-------|
| 1 | 🛡️ **SSH Log Analysis** | 1,200 SSH events | Brute-force detection, failed login analysis, geo-location mapping | [`SSH_LOG_ANALYSIS.md`](SSH_LOG_ANALYSIS.md) |
| 2 | 🌐 **Web Traffic Analysis** | 2,000 Apache events | HTTP status analysis, URI pattern detection, IP attribution | [`WEB_TRAFFIC_DASHBOARD.md`](WEB_TRAFFIC_DASHBOARD.md) |
| 3 | 🌐 **DNS Log Analysis** | 1,500 DNS events | TXT review, NXDOMAIN analysis, suspicious domain hunting | [`DNS_LOG_ANALYSIS.md`](DNS_LOG_ANALYSIS.md) |
| 4 | 📁 **FTP Log Analysis** | 1,200 FTP events | File transfer monitoring, anonymous access detection, command analysis | [`FTP_LOG_ANALYSIS.md`](FTP_LOG_ANALYSIS.md) |
| 5 | 📧 **SMTP Log Analysis** | 1,000 email events | Phishing detection, attachment analysis, TLS compliance | [`SMTP_LOG_ANALYSIS.md`](SMTP_LOG_ANALYSIS.md) |
| 6 | 🖧 **DHCP Log Analysis** | 800 DHCP events | Negative acknowledgements, IP lease monitoring, asset discovery | [`DHCP_LOG_ANALYSIS.md`](DHCP_LOG_ANALYSIS.md) |
| 7 | 🔒 **Tunnel Log Analysis** | 1,000 tunnel events | Covert channel detection, protocol analysis, persistent backdoor hunting | [`TUNNEL_LOG_ANALYSIS.md`](TUNNEL_LOG_ANALYSIS.md) |
| 8 | ☁️ **AWS GuardDuty** | 1,000 findings | Cloud threat detection, MITRE ATT&CK mapping, S3→Splunk pipeline | [`AWS_GUARDDUTY_ANALYSIS.md`](AWS_GUARDDUTY_ANALYSIS.md) |
| 9 | 🪟 **Windows Event Log** | 3,000 events | Failed logons, account lockouts, local group changes | [`WINDOWS_EVENT_LOG_ANALYSIS.md`](WINDOWS_EVENT_LOG_ANALYSIS.md) |
| 10 | 🔥 **Firewall Log Analysis** | 5,000 events | Policy decisions, denied ports, VPN sessions | [`FIREWALL_LOG_ANALYSIS.md`](FIREWALL_LOG_ANALYSIS.md) |
| 11 | 🖥️ **Sysmon Endpoint Monitoring** | 10,000 events | Parent processes, task files and DNS | [Guide](SYSMON_DASHBOARD.md) · [XML](xml/sysmon_dashboard.xml) |
| 12 | 🔐 **Active Directory Security** | 10,000 events | Lockouts, group additions and audit clearing | [Guide](AD_DASHBOARD.md) · [XML](xml/ad_dashboard.xml) |
| 13 | 💻 **PowerShell Activity Monitoring** | 10,000 events | Script origins and unsigned jobs | [Guide](POWERSHELL_DASHBOARD.md) · [XML](xml/powershell_dashboard.xml) |
| 14 | 🔑 **VPN Login Analysis** | 10,000 events | MFA denials and travel anomalies | [Guide](VPN_DASHBOARD.md) · [XML](xml/vpn_dashboard.xml) |
| 15 | 🛡️ **Ransomware Detection** | 10,000 events | File changes, canaries and snapshots | [Guide](EDR_DASHBOARD.md) · [XML](xml/edr_dashboard.xml) |
| 16 | 📧 **Microsoft 365 Security** | 10,000 events | Message, link and forwarding correlation | [Guide](M365_DASHBOARD.md) · [XML](xml/m365_dashboard.xml) |
| 17 | ☁️ **AWS CloudTrail Analysis** | 10,000 events | Cloud access and audit continuity | [Guide](CLOUDTRAIL_DASHBOARD.md) · [XML](xml/cloudtrail_dashboard.xml) |
| 18 | 🚨 **Suricata IDS Monitoring** | 10,000 events | DNS patterns, signatures and peer traffic | [Guide](SURICATA_DASHBOARD.md) · [XML](xml/suricata_dashboard.xml) |
| 19 | 📤 **Data Exfiltration Detection** | 10,000 events | Transfer volumes and removable media | [Guide](DLP_DASHBOARD.md) · [XML](xml/dlp_dashboard.xml) |
| 20 | 📊 **SOC Executive Overview** | Shared sources | Risk aggregation and IOC enrichment | [Guide](EXECUTIVE_DASHBOARD.md) · [XML](xml/executive_dashboard.xml) |
| 21 | 🎯 **MITRE ATT&CK Coverage** | Lookup catalog | Rule inventory and mapping review | [Guide](COVERAGE_DASHBOARD.md) · [XML](xml/coverage_dashboard.xml) |


> 🚨 **Automated Alert Rules** — [5 foundation searches](alerts/savedsearches.conf) · [28 new searches](detections/savedsearches.conf) · [Setup and validation guide](AUTOMATED_ALERT_RULES.md)

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/3oKIPnAiaMCws8nOsE/giphy.gif" width="30"> Dashboard Previews

### ✨ Version 2.0 previews

Expand a view to inspect the panels. The executive dashboard appears above.

<details>
<summary>🖥️ Sysmon Endpoint Monitoring</summary>

![Sysmon Endpoint Monitoring](screenshots/sysmon-dashboard.png)

[Guide](SYSMON_DASHBOARD.md) · [Simple XML](xml/sysmon_dashboard.xml)

</details>

<details>
<summary>🔐 Active Directory Security</summary>

![Active Directory Security](screenshots/ad-dashboard.png)

[Guide](AD_DASHBOARD.md) · [Simple XML](xml/ad_dashboard.xml)

</details>

<details>
<summary>💻 PowerShell Activity Monitoring</summary>

![PowerShell Activity Monitoring](screenshots/powershell-dashboard.png)

[Guide](POWERSHELL_DASHBOARD.md) · [Simple XML](xml/powershell_dashboard.xml)

</details>

<details>
<summary>🔑 VPN Login Analysis</summary>

![VPN Login Analysis](screenshots/vpn-dashboard.png)

[Guide](VPN_DASHBOARD.md) · [Simple XML](xml/vpn_dashboard.xml)

</details>

<details>
<summary>🛡️ Ransomware Detection</summary>

![Ransomware Detection](screenshots/edr-dashboard.png)

[Guide](EDR_DASHBOARD.md) · [Simple XML](xml/edr_dashboard.xml)

</details>

<details>
<summary>📧 Microsoft 365 Security</summary>

![Microsoft 365 Security](screenshots/m365-dashboard.png)

[Guide](M365_DASHBOARD.md) · [Simple XML](xml/m365_dashboard.xml)

</details>

<details>
<summary>☁️ AWS CloudTrail Analysis</summary>

![AWS CloudTrail Analysis](screenshots/cloudtrail-dashboard.png)

[Guide](CLOUDTRAIL_DASHBOARD.md) · [Simple XML](xml/cloudtrail_dashboard.xml)

</details>

<details>
<summary>🚨 Suricata IDS Monitoring</summary>

![Suricata IDS Monitoring](screenshots/suricata-dashboard.png)

[Guide](SURICATA_DASHBOARD.md) · [Simple XML](xml/suricata_dashboard.xml)

</details>

<details>
<summary>📤 Data Exfiltration Detection</summary>

![Data Exfiltration Detection](screenshots/dlp-dashboard.png)

[Guide](DLP_DASHBOARD.md) · [Simple XML](xml/dlp_dashboard.xml)

</details>

<details>
<summary>🎯 MITRE ATT&CK Coverage</summary>

![MITRE ATT&CK Coverage](screenshots/coverage-dashboard.png)

[Guide](COVERAGE_DASHBOARD.md) · [Simple XML](xml/coverage_dashboard.xml)

</details>

### 🛡️ SSH Log Analysis Dashboard

![SSH Dashboard](screenshots/dashboard-complete.png)

> **Panels:** Total SSH Events · Successful Logins · Failed Logins · Unauthenticated Connections · Failed Logins by Username · Brute Force IPs · Geo-Location Map

---

### 🌐 Web Traffic Analysis Dashboard

![Web Traffic Dashboard](screenshots/web-traffic-dashboard.png)

> **Panels:** Total Web Requests · Successful Responses · Client Errors (4xx) · Server Errors (5xx) · Top URIs · Top IPs · Geo-Location Map

---

### 🌐 DNS Log Analysis Dashboard

![DNS Dashboard](screenshots/dns-dashboard.png)

> **Panels:** Total DNS Queries · Successful Resolutions · NXDOMAIN Responses · Suspicious Queries · Top Queried Domains · Query Type Distribution · Suspicious Domain Table

---

### 📁 FTP Log Analysis Dashboard

![FTP Dashboard](screenshots/ftp-dashboard.png)

> **Panels:** Total FTP Events · Successful Transfers · Failed Operations · Suspicious Activity · Top Users · Command Distribution · Geo-Location Map

---

### 📧 SMTP Log Analysis Dashboard

![SMTP Dashboard](screenshots/smtp-dashboard.png)

> **Panels:** Total Emails · With Attachments · Unencrypted (No TLS) · Suspicious Emails · Top Senders · Attachment Types · Geo-Location Map

---

### 🖧 DHCP Log Analysis Dashboard

![DHCP Dashboard](screenshots/dhcp-dashboard.png)

> **Panels:** Total DHCP Events · Unique Devices · IP Assignments · Negative Acknowledgements · Message Type Distribution · Top Devices · DHCP NAK Table

---

### 🔒 Tunnel Log Analysis Dashboard

![Tunnel Dashboard](screenshots/tunnel-dashboard.png)

> **Panels:** Total Tunnel Events · Tunnels Established · Tunnels Terminated · Suspicious Tunnels · Protocol Distribution · Top Sources · Geo-Location Map

---

### ☁️ AWS GuardDuty Cloud Threat Dashboard

![GuardDuty Dashboard](screenshots/guardduty-dashboard.png)

> **Panels:** Total Findings · High/Medium/Low Severity · Finding Types · MITRE ATT&CK Tactics · Affected EC2 Instances · Compromised IAM Users · High Severity Detail Table · Threat Source Map

---

### 🪟 Windows Event Log Dashboard

![Windows Dashboard](screenshots/windows-dashboard.png)

> **Panels:** Total Events · Successful Logons · Failed Logons · Lockouts · Event IDs · Top Accounts · Repeated Failures · Administrator Changes · VPN Country Map

---

### 🔥 Firewall Log Analysis Dashboard

![Firewall Dashboard](screenshots/firewall-dashboard.png)

> **Panels:** Total Events · Allowed Sessions · Denied Sessions · Denied Source IPs · Policy Distribution · Denied Ports · Top Sources · Port Activity · WAN Country Map

*The Windows and firewall previews are offline renderings of synthetic records. The maps use simulated country labels and [Natural Earth](https://www.naturalearthdata.com/) boundaries.*

### 🚨 Automated Alert Rules

Investigate **10.24.60.102** at **13:20 UTC on 14 October 2026**. Follow 14 failed logons through a successful RDP session and a local Administrators group change. The [walkthrough](AUTOMATED_ALERT_RULES.md) includes expected results for the five foundation rules. See [28 additional rules](detections/README.md) for the normalized feeds.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/iY8CRBdQXODJSCERIr/giphy.gif" width="25"> Skills Demonstrated

| Category | Skills |
|----------|--------|
| **SIEM Operations** | Dashboard creation, panel configuration, shared time tokens, XML source editing |
| **SPL Queries** | `stats count`, `dc()`, `top`, `where`, `table`, `iplocation`, `geom`, `sort`, field filtering |
| **Threat Detection** | Brute-force identification, DNS pattern review, phishing triage, DHCP failures, covert channel analysis |
| **Cloud Security** | AWS GuardDuty, S3→SQS→Splunk pipeline, IAM credential compromise response, MITRE ATT&CK Cloud mapping |
| **Log Analysis** | SSH, Apache, DNS, FTP, SMTP, DHCP, Tunnel, GuardDuty, Windows and firewall logs (JSON) |
| **Geo-Intelligence** | IP-to-country resolution, choropleth mapping, geo-blocking recommendations |
| **Alerting** | Scheduled searches, five-minute thresholds, Windows and firewall correlation |
| **SOC Workflow** | Alert triage mindset, threat hunting queries, incident response playbooks, analyst tips embedded throughout |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/WUlplcMpOCEmTGBtBW/giphy.gif" width="25"> Quick Start

### Option 1 — Follow the Step-by-Step Guide

1. Pick a dashboard from the table above
2. Upload the corresponding log data from the `data/` folder into Splunk
3. Follow the task-by-task instructions to build each panel manually
4. Learn SPL by doing ✅

Run [both offline checks](tests/README.md) with Python 3.11+ from the repository root.

### Option 2 — One-Click XML Import

1. Open Splunk → **Dashboards** → **Create New Dashboard**
2. Click **Edit** → **Source** (top-left)
3. Paste the XML from any of the 21 dashboard files in `xml/`:
   - [`xml/ssh_dashboard.xml`](xml/ssh_dashboard.xml) — SSH Dashboard
   - [`xml/web_traffic_dashboard.xml`](xml/web_traffic_dashboard.xml) — Web Traffic Dashboard
   - [`xml/dns_dashboard.xml`](xml/dns_dashboard.xml) — DNS Dashboard
   - [`xml/ftp_dashboard.xml`](xml/ftp_dashboard.xml) — FTP Dashboard
   - [`xml/smtp_dashboard.xml`](xml/smtp_dashboard.xml) — SMTP Dashboard
   - [`xml/dhcp_dashboard.xml`](xml/dhcp_dashboard.xml) — DHCP Dashboard
   - [`xml/tunnel_dashboard.xml`](xml/tunnel_dashboard.xml) — Tunnel Dashboard
   - [`xml/guardduty_dashboard.xml`](xml/guardduty_dashboard.xml) — AWS GuardDuty Dashboard
   - [`xml/windows_dashboard.xml`](xml/windows_dashboard.xml) — Windows Event Log Dashboard
   - [`xml/firewall_dashboard.xml`](xml/firewall_dashboard.xml) — Firewall Log Analysis Dashboard
   - [`xml/sysmon_dashboard.xml`](xml/sysmon_dashboard.xml) — Sysmon Endpoint Monitoring
   - [`xml/ad_dashboard.xml`](xml/ad_dashboard.xml) — Active Directory Security
   - [`xml/powershell_dashboard.xml`](xml/powershell_dashboard.xml) — PowerShell Activity Monitoring
   - [`xml/vpn_dashboard.xml`](xml/vpn_dashboard.xml) — VPN Login Analysis
   - [`xml/edr_dashboard.xml`](xml/edr_dashboard.xml) — Ransomware Detection
   - [`xml/m365_dashboard.xml`](xml/m365_dashboard.xml) — Microsoft 365 Security
   - [`xml/cloudtrail_dashboard.xml`](xml/cloudtrail_dashboard.xml) — AWS CloudTrail Analysis
   - [`xml/suricata_dashboard.xml`](xml/suricata_dashboard.xml) — Suricata IDS Monitoring
   - [`xml/dlp_dashboard.xml`](xml/dlp_dashboard.xml) — Data Exfiltration Detection
   - [`xml/executive_dashboard.xml`](xml/executive_dashboard.xml) — SOC Executive Overview
   - [`xml/coverage_dashboard.xml`](xml/coverage_dashboard.xml) — MITRE ATT&CK Coverage
4. Click **Save** → Done 🚀

### Option 3 — Run the Windows and Firewall Alert Lab

Upload [Windows](data/windows_logs.json) and [firewall](data/firewall_logs.json) logs once with index `main`, sourcetype `_json` and timestamp field `ts`. Choose **All time** for the historical sample. [Validate the rules](AUTOMATED_ALERT_RULES.md) before scheduling them in a lab instance.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/fwbZnTftCXVocKzfxR/giphy.gif" width="30"> Project Structure

```
splunk-hands-on-project/
├── README.md + 22 lab guides
├── data/                  19 JSON datasets and replay guide
├── xml/                   21 Classic dashboards
├── screenshots/           Dashboard previews
├── alerts/                Five foundation searches
├── detections/            28 additional alerts and detection notes
├── lookups/               Asset, indicator and technique tables
├── investigations/        Analyst exercises and evidence indexes
├── incident-reports/      Seven worked cases
├── threat-hunting/        51 SPL hunts
├── playbooks/             Ten response procedures
├── mitre-attack/          Rule-to-technique inventory
├── scripts/               Data generation, replay and packaging
├── splunk-app/            Installable .spl
├── tests/                 Offline validation
└── .github/workflows/     CI checks
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/QssGEmpkyEOhBCb7e1/giphy.gif" width="25"> Prerequisites

| Requirement | Details |
|-------------|---------|
| **Splunk** | Enterprise (local) or Cloud — [free trial](https://www.splunk.com/en_us/download.html) works |
| **GeoIP** | Built-in `iplocation` command + `geo_countries` lookup (ships with Splunk) |
| **Knowledge** | Basic SPL, network protocols (SSH, HTTP, DNS, FTP, SMTP, DHCP), tunneling concepts, AWS basics |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/l46Cy1rHbQ92uuLXa/giphy.gif" width="30"> Data Sources Overview

The [data guide](data/README.md) lists all filenames, host requirements and timestamp settings, including the nine new normalized feeds.

### SSH Logs (`ssh_logs_new.json`) — 1,200 events

| Field | Example | Purpose |
|-------|---------|---------|
| `id.orig_h` | `31.184.137.182` | Source IP (attacker) |
| `event_type` | `Failed SSH Login` | Event classification |
| `username` | `root`, `admin` | Targeted account |
| `auth_attempts` | `8` | Number of auth attempts per session |

### Apache Logs (`apache_logs.json`) — 2,000 events

| Field | Example | Purpose |
|-------|---------|---------|
| `ip` | `185.62.57.52` | Client IP |
| `method` | `GET` | HTTP method |
| `uri` | `/wp-admin` | Requested URI |
| `status` | `403` | HTTP response code |

### DNS Logs (`dns_logs.json`) — 1,500 events

| Field | Example | Purpose |
|-------|---------|---------|
| `query` | `malware-c2.evil.com` | Queried domain name |
| `qtype_name` | `A`, `TXT`, `MX` | DNS query type |
| `rcode_name` | `NOERROR`, `NXDOMAIN` | DNS response code |
| `classification` | `Suspicious` | Threat classification |

### FTP Logs (`ftp_logs.json`) — 1,200 events

| Field | Example | Purpose |
|-------|---------|---------|
| `user` | `anonymous`, `admin` | FTP username |
| `command` | `RETR`, `STOR`, `DELE` | FTP command |
| `arg` | `/tmp/malware.exe` | Target file path |
| `reply_code` | `226`, `550` | FTP reply code |

### SMTP Logs (`smtp_logs.json`) — 1,000 events

| Field | Example | Purpose |
|-------|---------|---------|
| `mailfrom` | `noreply@phishing-site.tk` | Sender email address |
| `rcptto` | `ceo@company.com` | Recipient email |
| `subject` | `URGENT: Password Reset` | Email subject line |
| `attachment_type` | `.exe`, `.pdf` | Attachment file type |

### DHCP Logs (`dhcp_logs.json`) — 800 events

| Field | Example | Purpose |
|-------|---------|---------|
| `msg_type` | `DISCOVER`, `ACK` | DHCP message type |
| `mac_address` | `DE:AD:BE:EF:00:01` | Device MAC address |
| `hostname` | `ROGUE-DEVICE` | Device hostname |
| `leased_ip` | `192.168.1.105` | Assigned IP address |

### Tunnel Logs (`tunnel_logs.json`) — 1,000 events

| Field | Example | Purpose |
|-------|---------|---------|
| `tunnel_type` | `GRE`, `Teredo`, `6to4` | Tunnel protocol |
| `action` | `tunnel_established` | Tunnel event type |
| `orig_bytes` | `245000` | Data transferred (bytes) |
| `classification` | `Suspicious` | Threat classification |

### GuardDuty Findings (`guardduty_findings.json`) — 1,000 findings

| Field | Example | Purpose |
|-------|---------|---------|
| `type` | `CryptoCurrency:EC2/BitcoinTool.B!DNS` | GuardDuty finding type |
| `severity` | `8` | Numeric severity (1-10) |
| `tactic` | `Impact` | MITRE ATT&CK tactic |
| `resourceType` | `EC2`, `IAMUser`, `S3Bucket` | Affected AWS resource |
| `sourceIP` | `91.234.56.78` | Threat actor source IP |
| `sourceCountry` | `Russia` | Geo-location of threat |

### Windows Security (`windows_logs.json`) — 3,000 events

| Field | Example | Purpose |
|-------|---------|---------|
| `EventID` | 4624, 4625, 4740, 4732 | Logon, failure, lockout or local group addition |
| `Computer`, `TargetUserName` | RDS01.corp.example, r.sen | System and target account or group |
| `TargetLogonId`, `SubjectLogonId` | Hexadecimal identifier | Connect a logon to an action on the same system |

### Firewall (`firewall_logs.json`) — 5,000 events

| Field | Example | Purpose |
|-------|---------|---------|
| `action`, `rule` | allow, Remote-Staff | Policy decision and matching rule |
| `src_zone`, `dest_port` | VPN, 3389 | Session origin and requested service |
| `src_ip`, `src_port`, `dest_ip` | 10.24.60.102 → 10.24.2.32 | Match the Windows client address, IpPort and server |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/j2pOGeGYKe2xCCKwfi/giphy.gif" width="30"> Roadmap

- [x] SSH Log Analysis Dashboard + Guide
- [x] Web Traffic Analysis Dashboard + Guide
- [x] DNS Log Analysis Dashboard + Guide
- [x] FTP Log Analysis Dashboard + Guide
- [x] SMTP Log Analysis Dashboard + Guide
- [x] DHCP Log Analysis Dashboard + Guide
- [x] Tunnel Log Analysis Dashboard + Guide
- [x] AWS GuardDuty Cloud Threat Dashboard + Guide
- [x] Standalone XML files for all 21 dashboards
- [x] Sample datasets with investigation scenarios (107,700 total events)
- [x] Dashboard screenshots and data previews
- [x] Windows Event Log Dashboard
- [x] Firewall Log Analysis Dashboard
- [x] Automated Alert Rules (saved searches)
- [x] Sysmon, Active Directory, PowerShell, VPN and ransomware labs
- [x] Microsoft 365, CloudTrail, Suricata and data loss investigations
- [x] SOC executive and ATT&CK coverage dashboards
- [x] Risk scoring, threat intelligence lookup and case evidence
- [x] Threat hunts, response playbooks, replay, app packaging and CI
- [ ] Record live Splunk acceptance results

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/LnQjpWaON8nhr21vNW/giphy.gif" width="30"> Contributing

We welcome contributions! Read the full guide: **[`CONTRIBUTING.md`](CONTRIBUTING.md)**

| Action | How |
|--------|-----|
| ⭐ **Star** | Show your support — helps others discover this project |
| 🍴 **Fork** | Clone and build your own dashboards |
| � **Report Bug** | [Open an Issue](https://github.com/Ak-cybe/splunk-hands-on-project/issues/new) |
| 💡 **Suggest Feature** | Request a new dashboard or analysis module |
| 🔒 **Security** | Report vulnerabilities via [`SECURITY.md`](SECURITY.md) |

<div align="center">

### If you found this helpful, please consider giving it a ⭐!

<img src="https://media.giphy.com/media/dWesBcTLavkZuG35MI/giphy.gif" width="400" />

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## 💬 Join Our WhatsApp Community

<div align="center">

<img src="https://img.shields.io/badge/WhatsApp-Join%20Channel-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp Badge"/>

<br/><br/>

### 🚀 **FREE & Premium IT Learning Resources — All in One Channel**

<a href="https://whatsapp.com/channel/0029VbCTIha7YScxsJGpj60Y">
<img src="https://img.shields.io/badge/👉_JOIN_NOW-25D366?style=for-the-badge&logo=whatsapp&logoColor=white&labelColor=128C7E" height="50" alt="Join WhatsApp Channel"/>
</a>

<br/><br/>

</div>
👤 About the owner

🔒 **[Amresh Kumar](https://github.com/Ak-cybe)**

🎓 BCA final years student | Cybersecurity & Ethical Hacking Enthusiast

☁️ AWS Cloud Security | 🤖 AI in Security

🎯 Building Practical SOC & AI Security Skills Through Detection

💡 Building automated SOC workflows that turn hours of manual triage into seconds of machine precision

> 📢 **We provide FREE & Premium IT learning resources** — cybersecurity PDFs, AI tools, coding projects, cloud computing materials, networking labs, desktop support notes, interview preparation content, practical tutorials, and career-focused tech education to help students and beginners build real-world IT skills.

| 📚 What You Get | 🎯 Topics Covered |
|:----------------|:-------------------|
| 🔒 Cybersecurity PDFs & Labs | Pentesting, SOC, Blue Team, Red Team |
| 🤖 AI Tools & Resources | ChatGPT, Claude, AI automation workflows |
| 💻 Coding Projects | Python, JavaScript, full-stack development |
| ☁️ Cloud Computing Materials | AWS, Azure, GCP labs & study guides |
| 🌐 Networking Labs | CCNA, CompTIA Network+, packet analysis |
| 🖥️ Desktop Support Notes | IT support, helpdesk, troubleshooting |
| 📝 Interview Preparation | Resume tips, STAR answers, mock Q&A |
| 🎓 Certification Materials | Security+, CySA+, AZ-500, AWS SAA |
| 🛠️ Practical Tutorials | Hands-on labs, real-world projects |
| 📈 Career-Focused Education | Job hunting, portfolio building, skills roadmaps |

<div align="center">

**Whether you want to learn cybersecurity, networking, cloud computing, coding, system administration, AI tools, or prepare for IT jobs and certifications — this channel shares valuable educational content, practical labs, and premium study materials for tech learners.**

<br/>

### 📲 [**Click Here to Join the WhatsApp Channel →**](https://whatsapp.com/channel/0029VbCTIha7YScxsJGpj60Y)

<br/>

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<div align="center">

### 💀 Threat Coverage Matrix

[Explore the 27 rule mappings](mitre-attack/README.md) · [Coverage dashboard](COVERAGE_DASHBOARD.md)

![Coverage inventory](screenshots/coverage-dashboard.png)

</div>

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<div align="center">

<img src="https://media.giphy.com/media/LnQjpWaON8nhr21vNW/giphy.gif" width="60" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=16&duration=4000&pause=1000&color=00F5FF&center=true&vCenter=true&repeat=true&width=500&lines=Built+with+%E2%9D%A4%EF%B8%8F+by+Amresh+Kumar;SOC+Analyst+Portfolio+%7C+Version+2.0;21+Dashboards+%7C+107%2C700+Events+%7C+Cloud+%2B+On-Prem" alt="Footer" />

![Views](https://komarev.com/ghpvc/?username=amresh-splunk-soc&label=Profile+Views&color=00f5ff&style=flat-square)
![Stars](https://img.shields.io/github/stars/Ak-cybe/splunk-hands-on-project?style=flat-square&color=00F5FF)
![Forks](https://img.shields.io/github/forks/Ak-cybe/splunk-hands-on-project?style=flat-square&color=FF6B6B)
![Last Commit](https://img.shields.io/github/last-commit/Ak-cybe/splunk-hands-on-project?style=flat-square&color=66BB6A)
![License](https://img.shields.io/github/license/Ak-cybe/splunk-hands-on-project?style=flat-square&color=AB47BC)
![Repo Size](https://img.shields.io/github/repo-size/Ak-cybe/splunk-hands-on-project?style=flat-square&color=FFA726)

**📜 License:** [MIT](LICENSE) — Free to use, modify, and share

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,12,19,24,30&height=80&section=footer" width="100%" />

</div>
