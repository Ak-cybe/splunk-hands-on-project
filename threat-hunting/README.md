# 🔎 Threat hunting library

51 read-only SPL searches. Load the matching fixture, use **All time**, and install the app for the indicator lookup. A hunt may legitimately return no rows. Record the time range, scope, signal and a benign explanation before escalating.

## SYSMON

### H-01 — Which process parents launch multiple images?

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" (action=process_start)
| stats dc(image) AS images values(image) AS children by parent
| sort - images
```

### H-02 — Which clients contact a DNS peer directly?

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" (action=network_connect dest_port=53)
| stats count by asset image dest_ip
```

### H-03 — Which endpoint wrote into the task area?

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" (file_area=*)
| table _time user asset image file_area record_id
```

### H-04 — Which processes have the most registry observations?

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" (action=registry_set)
| top limit=8 image
```

### H-05 — Which endpoints see the most file creation?

```spl
index=main sourcetype="_json" source="*sysmon_logs.json" (action=file_create)
| stats count by asset
| sort 10 - count
```

## AD

### H-06 — Which identities hit several lockouts in an hour?

```spl
index=main sourcetype="_json" source="*ad_logs.json" (action=account_lockout)
| bin _time span=1h
| stats count by _time user dc
| where count>1
```

### H-07 — Which members received privileged access?

```spl
index=main sourcetype="_json" source="*ad_logs.json" (group_name=*)
| table _time dc user group_name member
```

### H-08 — Was a group addition followed by audit clearing?

```spl
index=main sourcetype="_json" source="*ad_logs.json" (event_code=4728 OR event_code=1102)
| stats min(eval(if(event_code=4728,_time,null()))) AS added max(eval(if(event_code=1102,_time,null()))) AS cleared by user asset
| where cleared>added
```

### H-09 — Where are failed network logons concentrated?

```spl
index=main sourcetype="_json" source="*ad_logs.json" (action=logon_failure)
| top limit=10 src_ip
```

### H-10 — Which controllers report password changes?

```spl
index=main sourcetype="_json" source="*ad_logs.json" (action=password_change)
| timechart span=1h count by dc
```

## POWERSHELL

### H-11 — Which parents initiated unsigned scripts?

```spl
index=main sourcetype="_json" source="*powershell_logs.json" (signed=no)
| stats values(script) AS scripts by parent asset
```

### H-12 — Which jobs run on domain controllers?

```spl
index=main sourcetype="_json" source="*powershell_logs.json" (asset=DC*)
| table _time script user parent signed
```

### H-13 — Which identities have mixed signing status?

```spl
index=main sourcetype="_json" source="*powershell_logs.json" (script=*)
| stats dc(signed) AS statuses by user
| where statuses>1
```

### H-14 — Which scripts have the widest distribution?

```spl
index=main sourcetype="_json" source="*powershell_logs.json" (script=*)
| stats dc(asset) AS devices by script
| sort - devices
```

### H-15 — When does inventory collection peak?

```spl
index=main sourcetype="_json" source="*powershell_logs.json" (action=inventory)
| timechart span=30m count
```

## VPN

### H-16 — How long separates different country observations?

```spl
index=main sourcetype="_json" source="*vpn_logs.json" (action=connected)
| sort 0 user _time
| streamstats current=f last(country) AS prior last(_time) AS previous by user
| eval seconds=_time-previous
| where country!=prior AND seconds<600
```

### H-17 — Which gateways record MFA denials?

```spl
index=main sourcetype="_json" source="*vpn_logs.json" (mfa=denied)
| stats count dc(user) AS users by gateway
```

### H-18 — Who received the RDS01 client lease?

```spl
index=main sourcetype="_json" source="*vpn_logs.json" (tunnel_ip=10.24.60.102)
| table _time user src_ip country tunnel_ip
```

### H-19 — Which source has repeated authentication failures?

```spl
index=main sourcetype="_json" source="*vpn_logs.json" (action=login_failed)
| bin _time span=5m
| stats count by _time src_ip
| sort 10 - count
```

### H-20 — Which remote users connected outside approved shifts?

```spl
index=main sourcetype="_json" source="*vpn_logs.json" (shift=off_hours)
| stats values(asset) AS assets values(country) AS countries by user
```

## EDR

### H-21 — Which extensions account for most renames?

```spl
index=main sourcetype="_json" source="*edr_logs.json" (action=file_rename)
| top file_ext
```

### H-22 — How many distinct files changed per minute?

```spl
index=main sourcetype="_json" source="*edr_logs.json" (file_id=*)
| timechart span=1m dc(file_id) by asset
```

### H-23 — Which processes touched a canary?

```spl
index=main sourcetype="_json" source="*edr_logs.json" (action=canary_write)
| table _time user asset process volume
```

### H-24 — How does snapshot removal compare with creation?

```spl
index=main sourcetype="_json" source="*edr_logs.json" (action=snapshot_*)
| chart count over volume by action
```

### H-25 — Which hosts have file changes but no backup event in this selection?

```spl
index=main sourcetype="_json" source="*edr_logs.json" (volume=*)
| stats count(eval(action="file_write")) AS writes count(eval(action="backup_complete")) AS backups by asset
| where writes>0 AND backups=0
```

## M365

### H-26 — Did the same user receive and click a message?

```spl
index=main sourcetype="_json" source="*m365_logs.json" (object_id=msg-*)
| stats values(action) AS stages dc(action) AS steps by user object_id
| where steps>=2
```

### H-27 — Which external rules appeared in Exchange?

```spl
index=main sourcetype="_json" source="*m365_logs.json" (workload=Exchange forwarding=*)
| table _time user forwarding object_id
```

### H-28 — Which users download many files in one hour?

```spl
index=main sourcetype="_json" source="*m365_logs.json" (action=FileDownloaded)
| bin _time span=1h
| stats dc(object_id) AS files by _time user
| sort 10 - files
```

### H-29 — Which link domains appear in the IOC lookup?

```spl
index=main sourcetype="_json" source="*m365_logs.json" (link_domain=*)
| lookup soc_iocs.csv indicator AS link_domain OUTPUT context
| where isnotnull(context)
| table user object_id link_domain context
```

### H-30 — How does tenant activity change by workload?

```spl
index=main sourcetype="_json" source="*m365_logs.json" (tenant=*)
| timechart span=1h count by workload
```

## CLOUDTRAIL

### H-31 — Which principal had a session followed by key creation?

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" (action=ConsoleLogin OR action=CreateAccessKey)
| stats min(eval(if(action="ConsoleLogin",_time,null()))) AS login max(eval(if(action="CreateAccessKey",_time,null()))) AS created by user
| where created>login
```

### H-32 — Which regions have the most object reads?

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" (action=GetObject)
| stats count by region
| sort - count
```

### H-33 — Which source combined multiple management actions?

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" (mfa=no)
| stats values(event_name) AS operations dc(event_name) AS distinct_ops by src_ip user
| where distinct_ops>1
```

### H-34 — Which roles show cross-region activity?

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" (action=AssumeRole)
| stats dc(region) AS regions by user
| where regions>1
```

### H-35 — When was the last trail stop observed?

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" (action=StopLogging)
| stats latest(ts) AS last_stop by account_id region user
```

## SURICATA

### H-36 — Which assets query many distinct TXT names?

```spl
index=main sourcetype="_json" source="*suricata_logs.json" (rrtype=TXT)
| stats dc(query) AS names by asset dest_ip
```

### H-37 — Which protocols reached a monitored peer?

```spl
index=main sourcetype="_json" source="*suricata_logs.json" (dest_ip=203.0.113.222)
| stats count by proto dest_port asset
```

### H-38 — Which signatures fired and when?

```spl
index=main sourcetype="_json" source="*suricata_logs.json" (signature=*)
| stats min(ts) AS first_seen count by signature probe
```

### H-39 — Which destinations attract the most distinct clients?

```spl
index=main sourcetype="_json" source="*suricata_logs.json" (action=tls_flow)
| stats dc(src_ip) AS clients by dest_ip
| sort 10 - clients
```

### H-40 — Which resolver observations coincide with an alert?

```spl
index=main sourcetype="_json" source="*suricata_logs.json" (dest_port=53)
| bin _time span=5m
| stats values(action) AS actions count(eval(action="ids_alert")) AS alerts by _time asset
| where alerts>0
```

## DLP

### H-41 — Which destinations receive restricted files?

```spl
index=main sourcetype="_json" source="*dlp_logs.json" (sensitivity=restricted)
| stats sum(bytes_out) AS bytes by destination
```

### H-42 — Who sent files over multiple channels?

```spl
index=main sourcetype="_json" source="*dlp_logs.json" (sensitivity=restricted)
| stats values(action) AS channels dc(action) AS kinds by user
| where kinds>1
```

### H-43 — Which exports stay under the volume threshold?

```spl
index=main sourcetype="_json" source="*dlp_logs.json" (action=external_upload)
| bin _time span=5m
| stats sum(bytes_out) AS bytes by _time user
| where bytes<300000000
```

### H-44 — Which removable devices appear in successful copies?

```spl
index=main sourcetype="_json" source="*dlp_logs.json" (action=usb_copy)
| table _time user asset destination sensitivity
```

### H-45 — What is the daily distribution of approved sync sizes?

```spl
index=main sourcetype="_json" source="*dlp_logs.json" (action=approved_sync)
| stats median(bytes_out) AS median_bytes perc95(bytes_out) AS p95_bytes by asset
| sort 10 - p95_bytes
```

## WINDOWS

### H-46 — Which caller initiated a lockout?

```spl
index=main sourcetype="_json" source="*windows_logs.json" (EventID=4740)
| stats count by CallerComputerName TargetUserName
```

### H-47 — Which successful session IDs also changed a group?

```spl
index=main sourcetype="_json" source="*windows_logs.json" (EventID=4624 OR EventID=4732)
| eval session=coalesce(TargetLogonId,SubjectLogonId)
| stats values(EventID) AS codes dc(EventID) AS stages by Computer session
| where stages=2
```

### H-48 — Which logon types record the most failures?

```spl
index=main sourcetype="_json" source="*windows_logs.json" (EventID=4625)
| stats count by LogonType SubStatus
```

## FIREWALL

### H-49 — Which denied sources touched multiple hosts?

```spl
index=main sourcetype="_json" source="*firewall_logs.json" (action=deny)
| stats dc(dest_ip) AS hosts by src_ip
| where hosts>1
| sort - hosts
```

### H-50 — Which policy allows the largest response volume?

```spl
index=main sourcetype="_json" source="*firewall_logs.json" (action=allow)
| stats sum(bytes_received) AS received by rule
| sort - received
```

### H-51 — Which RDP client ports can be matched to logons?

```spl
index=main sourcetype="_json" source="*firewall_logs.json" (dest_port=3389 src_zone=VPN action=allow)
| table _time src_ip src_port dest_ip session_id
```
