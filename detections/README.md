# 🚨 Detection Engineering Lab

[Home](../README.md) · [Five Windows and firewall rules](../AUTOMATED_ALERT_RULES.md) · [28 additional searches](savedsearches.conf) · [Coverage](../mitre-attack/README.md)

Choose **All time** for one historical import. Each section gives the expected entity and measured value per matching five-minute UTC bucket. A result is a lead. Rule severity uses Splunk levels 3 (warning), 4 (error) and 5 (severe). For a negative control, remove the matching entity from the sample or restrict the search to a quiet bucket. The group should disappear.

Use the packaged app or merge these stanzas into a dedicated lab app alongside the original five. All new schedules are disabled on import. Enable selected rules after replay testing. Every five minutes they check the preceding completed five-minute window with five minutes of ingestion delay. Trigger when results exceed zero. Actions only track results internally. Disable the search to roll back.

<a id="sysmon-01"></a>

## SYSMON-01 — Office child PowerShell

Severity **5** · [T1059.001](https://attack.mitre.org/techniques/T1059/001/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" sensor=sysmon parent=winword.exe image=powershell.exe
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — FIN-05 (1).

**Benign explanation** — Signed add-in. Verify parent process and script owner.

<a id="sysmon-02"></a>

## SYSMON-02 — Task folder write

Severity **4** · [T1053.005](https://attack.mitre.org/techniques/T1053/005/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" sensor=sysmon file_area=scheduled_tasks
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — DC01 (1).

**Benign explanation** — Software installer. Match the task author to a change record.

<a id="sysmon-03"></a>

## SYSMON-03 — DNS from web worker

Severity **3** · [T1071.004](https://attack.mitre.org/techniques/T1071/004/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" sensor=sysmon image=worker.exe dest_port=53
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — WEB01 (1).

**Benign explanation** — Service discovery. Check resolver policy and destination.

<a id="ad-01"></a>

## AD-01 — Domain administrators addition

Severity **5** · [T1098](https://attack.mitre.org/techniques/T1098/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*ad_logs.json" sensor=ad action=admin_added group_name="Domain Admins"
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — adm.ops (1).

**Benign explanation** — Approved elevation. Verify member, approver and change expiry.

<a id="ad-02"></a>

## AD-02 — Repeated lockouts

Severity **3** · [T1110](https://attack.mitre.org/techniques/T1110/) · Group by **user** · Trigger at **count ≥ 3**

```spl
index=main sourcetype="_json" source="*ad_logs.json" sensor=ad action=account_lockout
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=3
```

**Expected** — svc_print (4).

**Benign explanation** — Stale service password. Find the caller before requesting a reset.

<a id="ad-03"></a>

## AD-03 — Security audit cleared

Severity **5** · [T1685.005](https://attack.mitre.org/techniques/T1685/005/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*ad_logs.json" sensor=ad event_code=1102
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — DC01 (1).

**Benign explanation** — Authorized log rotation. Preserve forwarded records and identify the actor.

<a id="powershell-01"></a>

## POWERSHELL-01 — Unsigned script from Word

Severity **4** · [T1059.001](https://attack.mitre.org/techniques/T1059/001/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell parent=winword.exe signed=no
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — n.shah (1).

**Benign explanation** — Internal reporting macro. Correlate the document with mail delivery.

<a id="powershell-02"></a>

## POWERSHELL-02 — Unsigned scheduled job

Severity **4** · [T1053.005](https://attack.mitre.org/techniques/T1053/005/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell action=scheduled_task signed=no
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — DC01 (1).

**Benign explanation** — New deployment task. Check the registration ticket and execution identity.

<a id="powershell-03"></a>

## POWERSHELL-03 — Unsigned bulk file operation

Severity **4** · [T1059.001](https://attack.mitre.org/techniques/T1059/001/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell action=bulk_file_change signed=no
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — svc_index (1).

**Benign explanation** — Migration utility. Compare changed paths to the approved scope.

<a id="vpn-01"></a>

## VPN-01 — Remote login failure burst

Severity **3** · [T1110](https://attack.mitre.org/techniques/T1110/) · Group by **user** · Trigger at **count ≥ 8**

```spl
index=main sourcetype="_json" source="*vpn_logs.json" sensor=vpn action=login_failed
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=8
```

**Expected** — svc_print (9).

**Benign explanation** — Expired credentials. Review MFA decisions and source addresses.

<a id="vpn-02"></a>

## VPN-02 — Impossible travel candidate

Severity **4** · [T1078](https://attack.mitre.org/techniques/T1078/) · Group by **user** · Trigger at **dc(country) ≥ 2**

```spl
index=main sourcetype="_json" source="*vpn_logs.json" sensor=vpn action=connected
| bin _time span=5m
| stats dc(country) AS observed values(action) AS evidence by _time user
| where observed>=2
```

**Expected** — travel.test (2).

**Benign explanation** — VPN egress rotation. Verify physical location with the user through a trusted channel.

<a id="vpn-03"></a>

## VPN-03 — Privileged off-hours session

Severity **4** · [T1133](https://attack.mitre.org/techniques/T1133/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*vpn_logs.json" sensor=vpn action=connected is_admin=yes shift=off_hours
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — adm.ops (1).

**Benign explanation** — On-call support. Compare gateway time to the duty roster.

<a id="edr-01"></a>

## EDR-01 — Rapid file extension changes

Severity **5** · [T1486](https://attack.mitre.org/techniques/T1486/) · Group by **asset** · Trigger at **dc(file_id) ≥ 25**

```spl
index=main sourcetype="_json" source="*edr_logs.json" sensor=edr action=file_rename file_ext=locked
| bin _time span=5m
| stats dc(file_id) AS observed values(action) AS evidence by _time asset
| where observed>=25
```

**Expected** — FS02 (46).

**Benign explanation** — Approved bulk rename. Check file readability on a protected copy.

<a id="edr-02"></a>

## EDR-02 — Canary modified

Severity **5** · [T1486](https://attack.mitre.org/techniques/T1486/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*edr_logs.json" sensor=edr action=canary_write
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — FS02 (1).

**Benign explanation** — Backup validation. Preserve the canary audit and process tree.

<a id="edr-03"></a>

## EDR-03 — Restore point removed

Severity **4** · [T1490](https://attack.mitre.org/techniques/T1490/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*edr_logs.json" sensor=edr action=snapshot_removed
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — FS02 (1).

**Benign explanation** — Retention cleanup. Verify protection of remaining restore points.

<a id="m365-01"></a>

## M365-01 — Sender validation failed on linked mail

Severity **3** · [T1566.002](https://attack.mitre.org/techniques/T1566/002/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 action=MessageDelivered spf=fail link_domain=*
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — n.shah (1).

**Benign explanation** — Legitimate forwarding. Collect headers and check the sender independently.

<a id="m365-02"></a>

## M365-02 — Click on watchlisted domain

Severity **4** · [T1566.002](https://attack.mitre.org/techniques/T1566/002/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 action=LinkClicked link_domain=invoice.example
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — n.shah (1).

**Benign explanation** — Mail scanner. Compare the click with endpoint activity.

<a id="m365-03"></a>

## M365-03 — External mailbox forwarding

Severity **5** · [T1114.003](https://attack.mitre.org/techniques/T1114/003/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 action=InboxRuleCreated forwarding=external
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — n.shah (1).

**Benign explanation** — Approved partner workflow. Review the rule owner and external recipients.

<a id="cloudtrail-01"></a>

## CLOUDTRAIL-01 — Console session without MFA

Severity **4** · [T1078.004](https://attack.mitre.org/techniques/T1078/004/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" sensor=cloudtrail action=ConsoleLogin mfa=no
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — ops.audit (1).

**Benign explanation** — Federated sign-in. Review identity provider records.

<a id="cloudtrail-02"></a>

## CLOUDTRAIL-02 — Access key created

Severity **4** · [T1098.001](https://attack.mitre.org/techniques/T1098/001/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" sensor=cloudtrail action=CreateAccessKey
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — ops.audit (1).

**Benign explanation** — Planned rotation. Identify the principal and approved key owner.

<a id="cloudtrail-03"></a>

## CLOUDTRAIL-03 — Cloud audit trail stopped

Severity **5** · [T1685.002](https://attack.mitre.org/techniques/T1685/002/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" sensor=cloudtrail action=StopLogging
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — AWS-PROD (1).

**Benign explanation** — Trail migration. Confirm alternate delivery and the last received event.

<a id="suricata-01"></a>

## SURICATA-01 — Many distinct TXT questions

Severity **4** · [T1071.004](https://attack.mitre.org/techniques/T1071/004/) · Group by **asset** · Trigger at **dc(query) ≥ 20**

```spl
index=main sourcetype="_json" source="*suricata_logs.json" sensor=suricata rrtype=TXT
| bin _time span=5m
| stats dc(query) AS observed values(action) AS evidence by _time asset
| where observed>=20
```

**Expected** — WEB01 (35).

**Benign explanation** — Service discovery. Review names, TTLs and resolver ownership.

<a id="suricata-02"></a>

## SURICATA-02 — IDS event on alternate resolver

Severity **4** · [T1071.004](https://attack.mitre.org/techniques/T1071/004/) · Group by **asset** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*suricata_logs.json" sensor=suricata action=ids_alert dest_ip=203.0.113.222
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

**Expected** — WEB01 (1).

**Benign explanation** — Lab DNS exercise. Check the signature and client process.

<a id="suricata-03"></a>

## SURICATA-03 — TLS burst to monitored peer

Severity **3** · [T1071.001](https://attack.mitre.org/techniques/T1071/001/) · Group by **asset** · Trigger at **count ≥ 12**

```spl
index=main sourcetype="_json" source="*suricata_logs.json" sensor=suricata action=tls_flow dest_ip=203.0.113.222
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=12
```

**Expected** — SYNC01 (14).

**Benign explanation** — Periodic sync. Compare certificate identity and connection intervals.

<a id="dlp-01"></a>

## DLP-01 — Large outbound web transfer

Severity **4** · [T1567.002](https://attack.mitre.org/techniques/T1567/002/) · Group by **user** · Trigger at **sum(bytes_out) ≥ 300,000,000**

```spl
index=main sourcetype="_json" source="*dlp_logs.json" sensor=dlp action=external_upload
| bin _time span=5m
| stats sum(bytes_out) AS observed values(action) AS evidence by _time user
| where observed>=300000000
```

**Expected** — p.bose (552,000,000).

**Benign explanation** — Approved file exchange. Check volume and destination approval.

<a id="dlp-02"></a>

## DLP-02 — Restricted USB copy

Severity **5** · [T1052.001](https://attack.mitre.org/techniques/T1052/001/) · Group by **user** · Trigger at **count ≥ 1**

```spl
index=main sourcetype="_json" source="*dlp_logs.json" sensor=dlp action=usb_copy sensitivity=restricted
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

**Expected** — p.bose (1).

**Benign explanation** — Authorized offline review. Confirm device custody and data owner.

<a id="dlp-03"></a>

## DLP-03 — Repeated restricted uploads

Severity **4** · [T1567.002](https://attack.mitre.org/techniques/T1567/002/) · Group by **asset** · Trigger at **count ≥ 5**

```spl
index=main sourcetype="_json" source="*dlp_logs.json" sensor=dlp action=external_upload sensitivity=restricted
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=5
```

**Expected** — HR-10 (6).

**Benign explanation** — Business partner batch. Verify sharing policy and object inventory.

## RISK-01 — Risk across two or more sensors

Severity **5**. Each event with at least 15 points contributes once per record. Require 80 points and two sensors for the same user in five minutes. This is a standalone SPL model using simulated weights. It works independently of Splunk Enterprise Security.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* risk>=15
| bin _time span=5m
| stats sum(risk) AS score dc(sensor) AS feeds values(action) AS evidence by _time user
| where score>=80 AND feeds>=2
```

**Expected** — n.shah (160), svc_web (595), adm.ops (187), svc_index (1,167).

A high-volume feed can dominate the score. Review counts by sensor and verify user identity before escalation. A service account may span several endpoints. Late events and fixed bucket boundaries can split a sequence.
