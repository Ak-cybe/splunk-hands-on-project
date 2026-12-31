> **Lab 2.0** · Continue with [the RDS01 investigation](incident-reports/INC-001.md) and [replay instructions](data/README.md).

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=180&section=header&text=Firewall%20Log%20Analysis%20Dashboard&fontSize=32&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Network%20Security%20%7C%20Policy%20Decisions%20%7C%20Port%20Activity&descSize=14&descAlignY=55&descColor=FF8C32" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&duration=3000&pause=1000&color=FF8C32&center=true&vCenter=true&multiline=true&repeat=true&width=800&height=100&lines=%F0%9F%94%92+Splunk+SIEM+Dashboard;Firewall+Log+Analysis+Dashboard" alt="Typing SVG" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SIEM](https://img.shields.io/badge/SIEM-Dashboard-blue?style=for-the-badge)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![Firewall](https://img.shields.io/badge/Firewall-SOC_Lab-FF8C32?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)

</div>

> **Project Type:** SOC Analyst Lab — SIEM Dashboard Building<br>
> **Platform:** Splunk Classic Dashboard (Simple XML)<br>
> **Data Source:** [`firewall_logs.json`](data/firewall_logs.json) (5,000 synthetic events)<br>
> **Skill Level:** Intermediate

## 📸 Dashboard Preview

![Firewall Log Analysis Dashboard](screenshots/firewall-dashboard.png)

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

NGFW-HQ-01 records traffic across LAN, VPN and WAN zones. Addresses are private or reserved for examples. The lab records the session start in ts and includes the final policy decision and byte counts.

### Data Ingestion

1. In **Settings → Add Data → Upload**, select `data/firewall_logs.json`. Choose **_json**, host `FirewallCollector` and index `main` in a lab instance.
2. Check for one record per line and set the timestamp field to **ts** (UTC). Preview the date **14 October 2026** before submitting. Upload once.
3. Select **All time** and run this check. Expect 5,000 records and 5,000 matching timestamps.

```spl
index=main sourcetype="_json" source="*firewall_logs.json"
| eval parsed=strptime(substr(ts,1,23)."+0000","%Y-%m-%dT%H:%M:%S.%3N%z")
| stats count AS records count(eval(abs(_time-parsed)<1)) AS matching
```

If the count is zero, check the index, source filename and sourcetype. If the timestamps differ, correct timestamp extraction before testing the alerts.

### Create the Dashboard

Open **Dashboards → Create New Dashboard → Classic Dashboard**. Name it **Firewall Log Analysis Dashboard**. Paste the [complete XML](xml/firewall_dashboard.xml) into **Edit → Source** and save, or add the following panels manually. Use the shared time picker for all nine panels.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-1"></a>

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="30"> Task 1 — Overview Panels

### Panel 1.1 — Total Firewall Events

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*firewall_logs.json"
| stats count AS "Total Firewall Events"
```

**What this does:** Count one decision per session ID.

### Panel 1.2 — Allowed Sessions

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=allow
| stats count AS "Allowed Sessions"
```

**What this does:** Policy permitted the traffic. Authentication can still fail.

### Panel 1.3 — Denied Sessions

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny
| stats count AS "Denied Sessions"
```

**What this does:** Review the destination role and the rule that denied access.

### Panel 1.4 — Denied Source IPs

**Visualization:** Single Value

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny
| stats dc(src_ip) AS "Denied Source IPs"
```

**What this does:** Count each blocked source once, even if it contacted many ports.

### ✅ Task 1 Result

> 🔍 **SOC Analyst Tip** — 4,020 allowed and 980 denied decisions across 5,000 records.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-2"></a>

## <img src="https://media.giphy.com/media/iY8CRBdQXODJSCERIr/giphy.gif" width="30"> Task 2 — Activity Patterns

### Panel 2.1 — Traffic by Policy

**Visualization:** Pie

```spl
index=main sourcetype="_json" source="*firewall_logs.json"
| stats count by rule
| sort - count
```

**What this does:** Compare business services with the default deny policy.

### Panel 2.2 — Top Denied Destination Ports

**Visualization:** Bar

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny
| stats count by dest_port
| sort 8 - count dest_port
```

**What this does:** A port number suggests a service. Check app and transport before deciding what ran.

### ✅ Task 2 Result

> 🔍 **SOC Analyst Tip** — TCP port 22 leads with 165 denies. Inspect Default-Deny before assuming the service was exposed.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-3"></a>

## <img src="https://media.giphy.com/media/3oKIPEqDGUULpEU0aQ/giphy.gif" width="30"> Task 3 — Investigation & Geo-Location

### Panel 3.1 — Denied Sources • Top 8

**Visualization:** Statistics Table

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny
| stats count AS denies dc(dest_ip) AS targets dc(dest_port) AS ports by src_ip
| sort 8 - denies src_ip
```

**What this does:** Compare the number of targets with the range of destination ports.

### Panel 3.2 — WAN Sources • 10+ Denied Ports in 5 Minutes

**Visualization:** Statistics Table

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny src_zone=WAN
| bin _time span=5m
| stats dc(dest_port) AS ports count AS denies by _time src_ip dest_ip
| where ports>=10
| sort - ports
```

**What this does:** Count distinct ports per source and destination. Repeated retries on one port do not qualify.

### Panel 3.3 — Denied WAN Sessions by Source Country

**Visualization:** Choropleth Map

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny src_zone=WAN
| stats count by src_country
| geom geo_countries featureIdField="src_country"
```

**What this does:** Country labels are simulated for documentation IP ranges. Use them to pivot into policy and destination details.

### ✅ Task 3 Result

> 🔍 **SOC Analyst Tip** — Three clusters qualify. Compare 203.0.113.212 with 203.0.113.213 to see how the threshold affects triage.

<a id="layout"></a>

## 🏁 Final Dashboard Layout

| Row | Panels |
|-----|--------|
| 1 | Total Firewall Events · Allowed Sessions · Denied Sessions · Denied Source IPs |
| 2 | Traffic by Policy · Top Denied Destination Ports |
| 3 | Denied Sources • Top 8 · WAN Sources • 10+ Denied Ports in 5 Minutes |
| 4 | Denied WAN Sessions by Source Country |

## 📝 Complete Simple XML Reference

[Open xml/firewall_dashboard.xml](xml/firewall_dashboard.xml) · [Simple XML reference](https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/simple-xml-dashboards/9.4/simple-xml-reference/simple-xml-reference)

## 🔑 Key Takeaways for SOC Analysts

Compare a denied WAN session with a permitted VPN connection to 10.24.2.32. Use Windows events to check whether the permitted connection led to a logon.

Continue with [Automated Alert Rules](AUTOMATED_ALERT_RULES.md) to investigate both datasets together.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<div align="center">

[![Back to Main README](https://img.shields.io/badge/%E2%AC%85_Back_to_Main_README-000000?style=for-the-badge)](README.md)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=80&section=footer" width="100%" />
