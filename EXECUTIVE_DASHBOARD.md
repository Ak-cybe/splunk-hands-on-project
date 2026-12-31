<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=175&section=header&text=SOC%20Executive%20Overview&fontSize=30&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Splunk%20SIEM%20%7C%20SOC%20Analyst%20Lab%202.0&descAlignY=58" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&color=00C7CB&center=true&vCenter=true&width=800&lines=Splunk+SIEM+Dashboard;SOC+Executive+Overview" alt="SOC Executive Overview" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)
![Lab](https://img.shields.io/badge/Lab-2.0-00C7CB?style=for-the-badge)

</div>

# SOC Executive Overview

Load all nine [normalized feeds](data/README.md) and install both enrichment lookups via the [app](splunk-app/README.md). Use **main**, **_json**, timestamp **ts** in UTC, **All time** and the default user filter. To narrow the search, type an exact username. Check the source filename if no results appear.

## 📸 Dashboard Preview

![SOC Executive Overview](screenshots/executive-dashboard.png)

*Offline rendering from the bundled data. Splunk layout can vary.*

## 📋 Lab Setup & Prerequisites

Create a **Classic Dashboard**. Paste the [complete Simple XML](xml/executive_dashboard.xml) into **Edit → Source**. The examples below run in Search with the default filters.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 1 — Overview Panels

### Panel 1 — Normalized events

**Single** · Check ingestion volume before reviewing exceptions.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*"
| stats count AS events
```

### Panel 2 — Distinct users

**Single** · Count named identities including service accounts.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*"
| stats dc(user) AS users
```

### Panel 3 — Reporting assets

**Single** · Count distinct normalized asset names.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*"
| stats dc(asset) AS assets
```

### Panel 4 — Risk clusters

**Single** · Require two sensors and 80 points per user in five minutes.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*" risk>=15
| bin _time span=5m
| stats sum(risk) AS score dc(sensor) AS feeds values(action) AS evidence by _time user
| where score>=80 AND feeds>=2
| stats count AS clusters
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 2 — Activity Patterns

### Panel 5 — Events by sensor

**Pie** · Compare the mix of operations. Small slices can include high-priority events.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*"
| stats count by sensor
| sort - count sensor
```

### Panel 6 — Top assets by review volume

**Bar** · Count events with at least eight review points. Volume alone does not establish intent.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*" risk>=8
| stats count by asset
| sort 8 - count asset
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 3 — Investigation Table

### Panel 7 — Investigation queue • highest score first

**Table** · Pivot on record_id and verify adjacent activity. Risk is a synthetic triage weight.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*" risk>=8
| sort 0 - risk _time record_id
| eval indicator=coalesce(link_domain,destination,dest_ip,src_ip)
| lookup soc_iocs.csv indicator OUTPUT context confidence
| lookup soc_assets.csv asset OUTPUT owner tier
| table _time record_id user asset action country risk sensor owner tier context confidence
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 4 — Geo-Location Analysis

### Panel 8 — Activity by simulated country

**Map** · Country reflects a modeled location. Lab IP addresses are private or reserved.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* user="*"
| stats count by country
| geom geo_countries featureIdField="country"
```

## ✅ Expected Results

Normalized events **90,000** · Distinct users **89** · Reporting assets **91** · Risk clusters **4**

> 🔍 Start with **n.shah**. Match the mail object to FIN-05, then review the endpoint and PowerShell records. This overview covers the nine normalized feeds. Use [case 1](incident-reports/INC-001.md) for the Windows and firewall pivot.

[Back to README](README.md) · [Detection library](detections/README.md) · [Threat hunting](threat-hunting/README.md)
