# 🎯 ATT&CK coverage

This catalog maps 27 single-feed rules to investigation hypotheses. Cross-source scoring and the five foundation alerts are tracked separately. A mapping describes what to investigate, not confirmed adversary behavior. The dashboard counts rules, not incidents.

| Rule | Source | Analytic | MITRE technique |
|---|---|---|---|
| [SYSMON-01](../detections/README.md#sysmon-01) | sysmon | Office child PowerShell | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) |
| [SYSMON-02](../detections/README.md#sysmon-02) | sysmon | Task folder write | [T1053.005](https://attack.mitre.org/techniques/T1053/005/) |
| [SYSMON-03](../detections/README.md#sysmon-03) | sysmon | DNS from web worker | [T1071.004](https://attack.mitre.org/techniques/T1071/004/) |
| [AD-01](../detections/README.md#ad-01) | ad | Domain administrators addition | [T1098](https://attack.mitre.org/techniques/T1098/) |
| [AD-02](../detections/README.md#ad-02) | ad | Repeated lockouts | [T1110](https://attack.mitre.org/techniques/T1110/) |
| [AD-03](../detections/README.md#ad-03) | ad | Security audit cleared | [T1685.005](https://attack.mitre.org/techniques/T1685/005/) |
| [POWERSHELL-01](../detections/README.md#powershell-01) | powershell | Unsigned script from Word | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) |
| [POWERSHELL-02](../detections/README.md#powershell-02) | powershell | Unsigned scheduled job | [T1053.005](https://attack.mitre.org/techniques/T1053/005/) |
| [POWERSHELL-03](../detections/README.md#powershell-03) | powershell | Unsigned bulk file operation | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) |
| [VPN-01](../detections/README.md#vpn-01) | vpn | Remote login failure burst | [T1110](https://attack.mitre.org/techniques/T1110/) |
| [VPN-02](../detections/README.md#vpn-02) | vpn | Impossible travel candidate | [T1078](https://attack.mitre.org/techniques/T1078/) |
| [VPN-03](../detections/README.md#vpn-03) | vpn | Privileged off-hours session | [T1133](https://attack.mitre.org/techniques/T1133/) |
| [EDR-01](../detections/README.md#edr-01) | edr | Rapid file extension changes | [T1486](https://attack.mitre.org/techniques/T1486/) |
| [EDR-02](../detections/README.md#edr-02) | edr | Canary modified | [T1486](https://attack.mitre.org/techniques/T1486/) |
| [EDR-03](../detections/README.md#edr-03) | edr | Restore point removed | [T1490](https://attack.mitre.org/techniques/T1490/) |
| [M365-01](../detections/README.md#m365-01) | m365 | Sender validation failed on linked mail | [T1566.002](https://attack.mitre.org/techniques/T1566/002/) |
| [M365-02](../detections/README.md#m365-02) | m365 | Click on watchlisted domain | [T1566.002](https://attack.mitre.org/techniques/T1566/002/) |
| [M365-03](../detections/README.md#m365-03) | m365 | External mailbox forwarding | [T1114.003](https://attack.mitre.org/techniques/T1114/003/) |
| [CLOUDTRAIL-01](../detections/README.md#cloudtrail-01) | cloudtrail | Console session without MFA | [T1078.004](https://attack.mitre.org/techniques/T1078/004/) |
| [CLOUDTRAIL-02](../detections/README.md#cloudtrail-02) | cloudtrail | Access key created | [T1098.001](https://attack.mitre.org/techniques/T1098/001/) |
| [CLOUDTRAIL-03](../detections/README.md#cloudtrail-03) | cloudtrail | Cloud audit trail stopped | [T1685.002](https://attack.mitre.org/techniques/T1685/002/) |
| [SURICATA-01](../detections/README.md#suricata-01) | suricata | Many distinct TXT questions | [T1071.004](https://attack.mitre.org/techniques/T1071/004/) |
| [SURICATA-02](../detections/README.md#suricata-02) | suricata | IDS event on alternate resolver | [T1071.004](https://attack.mitre.org/techniques/T1071/004/) |
| [SURICATA-03](../detections/README.md#suricata-03) | suricata | TLS burst to monitored peer | [T1071.001](https://attack.mitre.org/techniques/T1071/001/) |
| [DLP-01](../detections/README.md#dlp-01) | dlp | Large outbound web transfer | [T1567.002](https://attack.mitre.org/techniques/T1567/002/) |
| [DLP-02](../detections/README.md#dlp-02) | dlp | Restricted USB copy | [T1052.001](https://attack.mitre.org/techniques/T1052/001/) |
| [DLP-03](../detections/README.md#dlp-03) | dlp | Repeated restricted uploads | [T1567.002](https://attack.mitre.org/techniques/T1567/002/) |

[Coverage dashboard](../COVERAGE_DASHBOARD.md) · [CSV](../lookups/soc_coverage.csv) · [MITRE Enterprise matrix](https://attack.mitre.org/matrices/enterprise/)
