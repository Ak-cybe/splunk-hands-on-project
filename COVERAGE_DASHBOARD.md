<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=175&section=header&text=MITRE%20ATT%26CK%20Coverage&fontSize=30&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Splunk%20SIEM%20%7C%20SOC%20Analyst%20Lab%202.0&descAlignY=58" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&color=00C7CB&center=true&vCenter=true&width=800&lines=Splunk+SIEM+Dashboard;MITRE+ATT%26CK+Coverage" alt="MITRE ATT&CK Coverage" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)
![Lab](https://img.shields.io/badge/Lab-2.0-00C7CB?style=for-the-badge)

</div>

# MITRE ATT&CK Coverage

Install the [app](splunk-app/README.md) or upload [soc_coverage.csv](lookups/soc_coverage.csv) as an app lookup. Filter by sensor, for example **sysmon**. This is a static inventory.

## 📸 Dashboard Preview

![MITRE ATT&CK Coverage](screenshots/coverage-dashboard.png)

*Offline rendering from the bundled data. Splunk layout can vary.*

## 📋 Lab Setup & Prerequisites

Create a **Classic Dashboard**. Paste the [complete Simple XML](xml/coverage_dashboard.xml) into **Edit → Source**. The examples below run in Search with the default filters.

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 1 — Overview Panels

### Panel 1 — Mapped rules

**Single** · Count selected catalog entries using count.

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats count AS total
```

### Panel 2 — Techniques

**Single** · Count selected catalog entries using dc(technique).

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats dc(technique) AS total
```

### Panel 3 — Sensors

**Single** · Count selected catalog entries using dc(sensor).

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats dc(sensor) AS total
```

### Panel 4 — Severity 5

**Single** · Count selected catalog entries using count(eval(severity=5)).

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats count(eval(severity=5)) AS total
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 2 — Activity Patterns

### Panel 5 — Rules by severity

**Pie** · Read this as rule priority.

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats count by severity
| sort - count severity
```

### Panel 6 — Most mapped techniques

**Bar** · More rules can mean overlap. Review their distinct conditions.

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| stats count by technique
| sort 8 - count technique
```

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="28"> Task 3 — Investigation Table

### Panel 7 — Detection inventory

**Table** · Cross-check each rule in the detection library.

```spl
| inputlookup soc_coverage.csv
| search sensor="*"
| table rule_id sensor title technique severity
| sort rule_id
```

## ✅ Expected Results

Mapped rules **27** · Techniques **18** · Sensors **9** · Severity 5 **8**

> 🔍 Filter to **edr**. Compare two different indicators mapped to T1486. See the [technique references](mitre-attack/README.md).

[Back to README](README.md) · [Detection library](detections/README.md) · [Threat hunting](threat-hunting/README.md)
