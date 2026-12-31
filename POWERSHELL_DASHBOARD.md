<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=175&section=header&text=PowerShell%20Activity%20Monitoring&fontSize=30&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Splunk%20SIEM%20%7C%20SOC%20Analyst%20Lab%202.0&descAlignY=58" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&color=00C7CB&center=true&vCenter=true&width=800&lines=Splunk+SIEM+Dashboard;PowerShell+Activity+Monitoring" alt="PowerShell Activity Monitoring" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)
![Lab](https://img.shields.io/badge/Lab-2.0-00C7CB?style=for-the-badge)

</div>

# PowerShell Activity Monitoring

Upload [data/powershell_logs.json](data/powershell_logs.json) once. Expect 10,000 records. Use **main**, **_json**, timestamp **ts** in UTC, **All time** and the default user filter. To narrow the search, type an exact username. Check the source filename if no results appear.

## 📸 Dashboard Preview

![PowerShell Activity Monitoring](screenshots/powershell-dashboard.png)

*Offline rendering from the bundled data. Splunk layout can vary.*

## 📋 Lab Setup & Prerequisites

Create a **Classic Dashboard**. Paste the [complete Simple XML](xml/powershell_dashboard.xml) into **Edit → Source**. The examples below run in Search with the default filters.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 1 — Overview Panels

### Panel 1 — Total events

**Single** · Check ingestion volume before reviewing exceptions.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*"
| stats count AS events
```

### Panel 2 — Word scripts

**Single** · Correlate the document with mail delivery. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*" parent=winword.exe signed=no
| stats count AS events
```

### Panel 3 — Unsigned tasks

**Single** · Check the registration ticket and execution identity. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*" action=scheduled_task signed=no
| stats count AS events
```

### Panel 4 — Bulk changes

**Single** · Compare changed paths to the approved scope. This panel counts raw events before grouping.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*" action=bulk_file_change signed=no
| stats count AS events
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 2 — Activity Patterns

### Panel 5 — Events by action

**Pie** · Compare the mix of operations. Small slices can include high-priority events.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*"
| stats count by action
| sort - count action
```

### Panel 6 — Top users by review volume

**Bar** · Count events with at least eight review points. Volume alone does not establish intent.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*" risk>=8
| stats count by user
| sort 8 - count user
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 3 — Investigation Table

### Panel 7 — Investigation queue • highest score first

**Table** · Pivot on record_id and verify adjacent activity. Risk is a synthetic triage weight.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*" risk>=8
| sort 0 - risk _time record_id
| table _time record_id user asset action country risk sensor
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 4 — Geo-Location Analysis

### Panel 8 — Activity by simulated country

**Map** · Country reflects a modeled location. Lab IP addresses are private or reserved.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell user="*"
| stats count by country
| geom geo_countries featureIdField="country"
```

## ✅ Expected Results

Total events **10,000** · Word scripts **1** · Unsigned tasks **1** · Bulk changes **1**

> 🔍 **[POWERSHELL-01](detections/README.md#powershell-01)** — Correlate the document with mail delivery. Possible benign cause — internal reporting macro.

> 🔍 **[POWERSHELL-02](detections/README.md#powershell-02)** — Check the registration ticket and execution identity. Possible benign cause — new deployment task.

> 🔍 **[POWERSHELL-03](detections/README.md#powershell-03)** — Compare changed paths to the approved scope. Possible benign cause — migration utility.



[Back to README](README.md) · [Detection library](detections/README.md) · [Threat hunting](threat-hunting/README.md)
