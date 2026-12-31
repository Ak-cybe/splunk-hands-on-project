<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=175&section=header&text=Microsoft%20365%20Security&fontSize=30&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Splunk%20SIEM%20%7C%20SOC%20Analyst%20Lab%202.0&descAlignY=58" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&color=00C7CB&center=true&vCenter=true&width=800&lines=Splunk+SIEM+Dashboard;Microsoft+365+Security" alt="Microsoft 365 Security" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)
![Lab](https://img.shields.io/badge/Lab-2.0-00C7CB?style=for-the-badge)

</div>

# Microsoft 365 Security

Upload [data/m365_logs.json](data/m365_logs.json) once. Expect 10,000 records. Use **main**, **_json**, timestamp **ts** in UTC, **All time** and the default user filter. To narrow the search, type an exact username. Check the source filename if no results appear.

## 📸 Dashboard Preview

![Microsoft 365 Security](screenshots/m365-dashboard.png)

*Offline rendering from the bundled data. Splunk layout can vary.*

## 📋 Lab Setup & Prerequisites

Create a **Classic Dashboard**. Paste the [complete Simple XML](xml/m365_dashboard.xml) into **Edit → Source**. The examples below run in Search with the default filters.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 1 — Overview Panels

### Panel 1 — Total events

**Single** · Check ingestion volume before reviewing exceptions.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*"
| stats count AS events
```

### Panel 2 — SPF failures with link

**Single** · Collect headers and check the sender independently. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*" action=MessageDelivered spf=fail link_domain=*
| stats count AS events
```

### Panel 3 — Watchlist clicks

**Single** · Compare the click with endpoint activity. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*" action=LinkClicked link_domain=invoice.example
| stats count AS events
```

### Panel 4 — External forwarding

**Single** · Review the rule owner and external recipients. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*" action=InboxRuleCreated forwarding=external
| stats count AS events
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 2 — Activity Patterns

### Panel 5 — Events by action

**Pie** · Compare the mix of operations. Small slices can include high-priority events.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*"
| stats count by action
| sort - count action
```

### Panel 6 — Top users by review volume

**Bar** · Count events with at least eight review points. Volume alone does not establish intent.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*" risk>=8
| stats count by user
| sort 8 - count user
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 3 — Investigation Table

### Panel 7 — Investigation queue • highest score first

**Table** · Pivot on record_id and verify adjacent activity. Risk is a synthetic triage weight.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*" risk>=8
| sort 0 - risk _time record_id
| table _time record_id user asset action country risk sensor
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 4 — Geo-Location Analysis

### Panel 8 — Activity by simulated country

**Map** · Country reflects a modeled location. Lab IP addresses are private or reserved.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 user="*"
| stats count by country
| geom geo_countries featureIdField="country"
```

## ✅ Expected Results

Total events **10,000** · SPF failures with link **1** · Watchlist clicks **1** · External forwarding **1**

> 🔍 **[M365-01](detections/README.md#m365-01)** — Collect headers and check the sender independently. Possible benign cause — legitimate forwarding.

> 🔍 **[M365-02](detections/README.md#m365-02)** — Compare the click with endpoint activity. Possible benign cause — mail scanner.

> 🔍 **[M365-03](detections/README.md#m365-03)** — Review the rule owner and external recipients. Possible benign cause — approved partner workflow.



[Back to README](README.md) · [Detection library](detections/README.md) · [Threat hunting](threat-hunting/README.md)
