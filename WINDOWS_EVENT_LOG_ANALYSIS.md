> **Lab 2.0** · Continue with [the RDS01 investigation](incident-reports/INC-001.md) and [replay instructions](data/README.md).

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=180&section=header&text=Windows%20Event%20Log%20Dashboard&fontSize=32&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Windows%20Security%20%7C%20Logons%20%7C%20Lockouts%20%7C%20Local%20Administrators&descSize=14&descAlignY=55&descColor=168CE0" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&duration=3000&pause=1000&color=168CE0&center=true&vCenter=true&multiline=true&repeat=true&width=800&height=100&lines=%F0%9F%94%92+Splunk+SIEM+Dashboard;Windows+Event+Log+Dashboard" alt="Typing SVG" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SIEM](https://img.shields.io/badge/SIEM-Dashboard-blue?style=for-the-badge)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![Windows](https://img.shields.io/badge/Windows-SOC_Lab-168CE0?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)

</div>

> **Project Type:** SOC Analyst Lab — SIEM Dashboard Building<br>
> **Platform:** Splunk Classic Dashboard (Simple XML)<br>
> **Data Source:** [`windows_logs.json`](data/windows_logs.json) (3,000 synthetic events)<br>
> **Skill Level:** Intermediate

## 📸 Dashboard Preview

![Windows Event Log Dashboard](screenshots/windows-dashboard.png)

*Offline rendering of the sample data. Splunk appearance may vary. Map boundaries from [Natural Earth](https://www.naturalearthdata.com/).*

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## 📋 Table of Contents

| # | Section | Status |
|---|---------|--------|
| 0 | [Lab Setup & Prerequisites](#lab-setup--prerequisites) | ⬜ |
| 1 | [Overview Panels](#task-1) | ⬜ |
| 2 | [Activity Patterns](#task-2) | ⬜ |
| 3 | [Investigation & Geo-Location](#task-3) | ⬜ |
| 4 | [Final Dashboard Layout](#layout) | ⬜ |

## Lab Setup & Prerequisites

These are normalized Security channel records. The collector host identifies the upload. Use Computer for the Windows system and EventRecordID within that computer. Only logon events carry client addresses.

### Data Ingestion

1. In **Settings → Add Data → Upload**, select `data/windows_logs.json`. Choose **_json**, host `WindowsCollector` and index `main` in a lab instance.
2. Check for one record per line and set the timestamp field to **ts** (UTC). Preview the date **14 October 2026** before submitting. Upload once.
3. Select **All time** and run this check. Expect 3,000 records and 3,000 matching timestamps.

```spl
index=main sourcetype="_json" source="*windows_logs.json"
| eval parsed=strptime(substr(ts,1,23)."+0000","%Y-%m-%dT%H:%M:%S.%3N%z")
| stats count AS records count(eval(abs(_time-parsed)<1)) AS matching
```

If the count is zero, check the index, source filename and sourcetype. If the timestamps differ, correct timestamp extraction before testing the alerts.

### Create the Dashboard

Open **Dashboards → Create New Dashboard → Classic Dashboard**. Name it **Windows Event Log Dashboard**. Paste the [complete XML](xml/windows_dashboard.xml) into **Edit → Source** and save, or add the following panels manually. Use the shared time picker for all nine panels.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-1"></a>

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="30"> Task 1 — Overview Panels

### Panel 1.1 — Total Security Events

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*windows_logs.json"
| stats count AS "Total Security Events"
```

**What this does:** Compare the count with the upload before interpreting any ratios.

### Panel 1.2 — Successful Logons

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4624
| stats count AS "Successful Logons"
```

**What this does:** Includes network sessions. Several sessions can belong to one user.

### Panel 1.3 — Failed Logons

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4625
| stats count AS "Failed Logons"
```

**What this does:** Inspect Status and SubStatus for the reason behind a failure.

### Panel 1.4 — Account Lockouts

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4740
| stats count AS "Account Lockouts"
```

**What this does:** Use CallerComputerName to trace the request from DC01 to the originating system.

### ✅ Task 1 Result

> 🔍 **SOC Analyst Tip** — 2,692 successful logons, 303 failures and 3 lockouts across 3,000 records.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-2"></a>

## <img src="https://media.giphy.com/media/iY8CRBdQXODJSCERIr/giphy.gif" width="30"> Task 2 — Activity Patterns

### Panel 2.1 — Security Events by ID

**Visualization:** Pie

```spl
index=main sourcetype="_json" source="*windows_logs.json"
| stats count by EventID
| sort - count
```

**What this does:** 4624 and 4625 describe logons. Review the less frequent 4740 and 4732 events separately.

### Panel 2.2 — Top Accounts by Failed Logons

**Visualization:** Bar

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4625
| stats count by TargetUserName
| sort 8 - count TargetUserName
```

**What this does:** Compare the daily total with the five-minute clusters below.

### ✅ Task 2 Result

> 🔍 **SOC Analyst Tip** — 4624 leads by volume. Compare r.sen with service accounts before prioritizing a case.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-3"></a>

## <img src="https://media.giphy.com/media/3oKIPEqDGUULpEU0aQ/giphy.gif" width="30"> Task 3 — Investigation & Geo-Location

### Panel 3.1 — Repeated Failures • 8+ in 5 Minutes

**Visualization:** Statistics Table

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4625
| bin _time span=5m
| stats count AS failures by _time src_ip TargetUserName Computer
| where failures>=8
| sort - failures
```

**What this does:** Group by account, source and computer to separate repeated failures from unrelated errors.

### Panel 3.2 — Local Administrators • New Members

**Visualization:** Statistics Table

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4732 TargetSid="S-1-5-32-544"
| table _time Computer SubjectUserName MemberName TargetUserName EventRecordID
| sort - _time
```

**What this does:** SubjectUserName made the change. MemberName identifies the added account. TargetUserName names the group.

### Panel 3.3 — Failed Remote Logons by VPN Country

**Visualization:** Choropleth Map

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4625 src_country!="Internal"
| stats count by src_country
| geom geo_countries featureIdField="src_country"
```

**What this does:** VPN addresses are private. The lab provides a simulated country for each remote session.

### ✅ Task 3 Result

> 🔍 **SOC Analyst Tip** — Four clusters and two group changes. At 13:20 UTC, follow r.sen on RDS01 from failure to success. Match TargetLogonId to SubjectLogonId on the 4732 event.

<a id="layout"></a>

## 🏁 Final Dashboard Layout

| Row | Panels |
|-----|--------|
| 1 | Total Security Events · Successful Logons · Failed Logons · Account Lockouts |
| 2 | Security Events by ID · Top Accounts by Failed Logons |
| 3 | Repeated Failures • 8+ in 5 Minutes · Local Administrators • New Members |
| 4 | Failed Remote Logons by VPN Country |

## 📝 Complete Simple XML Reference

[Open xml/windows_dashboard.xml](xml/windows_dashboard.xml) · [Simple XML reference](https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/simple-xml-dashboards/9.4/simple-xml-reference/simple-xml-reference)

## 🔑 Key Takeaways for SOC Analysts

Check the [4732 event fields](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732) before attributing the group change. Look up the matching firewall decision for 10.24.60.102.

Continue with [Automated Alert Rules](AUTOMATED_ALERT_RULES.md) to investigate both datasets together.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<div align="center">

[![Back to Main README](https://img.shields.io/badge/%E2%AC%85_Back_to_Main_README-000000?style=for-the-badge)](README.md)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=80&section=footer" width="100%" />
