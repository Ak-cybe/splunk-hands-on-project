<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=180&section=header&text=Automated%20Alert%20Rules&fontSize=32&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Scheduled%20Searches%20%7C%20Windows%20%7C%20Firewall%20%7C%20Correlation&descSize=14&descAlignY=55&descColor=F29724" width="100%" />

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&duration=3000&pause=1000&color=F29724&center=true&vCenter=true&multiline=true&repeat=true&width=800&height=100&lines=%F0%9F%94%92+Splunk+SIEM+Alerts;Automated+Alert+Rules" alt="Typing SVG" />

![Splunk](https://img.shields.io/badge/Splunk-000000?style=for-the-badge&logo=splunk&logoColor=white)
![SIEM](https://img.shields.io/badge/SIEM-Alerts-blue?style=for-the-badge)
![SOC](https://img.shields.io/badge/SOC-Analyst-red?style=for-the-badge)
![Alerts](https://img.shields.io/badge/Alerts-SOC_Lab-F29724?style=for-the-badge)
![SPL](https://img.shields.io/badge/SPL-Queries-orange?style=for-the-badge)

</div>

> **Project Type:** SOC Analyst Lab — Scheduled Alerts<br>
> **Platform:** Splunk Enterprise with scheduled alert permissions<br>
> **Configuration:** [alerts/savedsearches.conf](alerts/savedsearches.conf)<br>
> **Skill Level:** Intermediate

## 📋 Table of Contents

1. [Load the lab data](#task-1)
2. [Validate the five saved searches](#task-2)
3. [Schedule and verify alerts](#task-3)


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-1"></a>

## <img src="https://media.giphy.com/media/VgCDAzcKvsR6OM0uWg/giphy.gif" width="30"> Task 1 — Load Both Sources

Follow the [Windows](WINDOWS_EVENT_LOG_ANALYSIS.md) and [firewall](FIREWALL_LOG_ANALYSIS.md) ingestion checks first. Use an isolated lab and import each file once. Keep the original file names, index `main`, sourcetype `_json` and UTC event times. These searches use the normalized lab fields.

Run the searches below manually with **All time**. The sample is dated **14 October 2026**. Expected counts refer to result rows for the entire day. Several rules can describe one incident.

| Rule | Investigation | Severity | Expected rows |
|------|---------------|----------|--------------:|
| WIN-01 | Repeated failed logons | Warning (3) | 4 |
| WIN-02 | Success after repeated failures | Severe (5) | 1 |
| WIN-03 | Local Administrators member added | Error (4) | 2 |
| FW-01 | Denied ports per destination | Warning (3) | 3 |
| SOC-01 | VPN RDP failures across both sources | Error (4) | 1 |

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-2"></a>

## <img src="https://media.giphy.com/media/iY8CRBdQXODJSCERIr/giphy.gif" width="30"> Task 2 — Validate the Five Saved Searches

### WIN-01 — Repeated failed logons

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4625
| bin _time span=5m
| stats count AS failures by _time src_ip TargetUserName Computer
| where failures>=8
```

**Expected rows** — 4

> 🔍 **SOC Analyst Tip** — Check for stale service credentials. Compare the account with lockout events on DC01.

---

### WIN-02 — Success after repeated failures

```spl
index=main sourcetype="_json" source="*windows_logs.json" (EventID=4624 OR EventID=4625)
| eval bucket=floor(_time/300)*300
| eventstats min(eval(if(EventID=4624,_time,null()))) AS first_ok by bucket src_ip TargetUserName Computer
| where EventID=4625 AND _time<first_ok
| stats count AS failures by bucket src_ip TargetUserName Computer first_ok
| where failures>=8
| rename first_ok AS _time
```

**Expected rows** — 1

> 🔍 **SOC Analyst Tip** — Confirm the successful session with the user. The first success must follow eight failures in the same bucket. An earlier success in that bucket excludes the group.

---

### WIN-03 — Local Administrators member added

```spl
index=main sourcetype="_json" source="*windows_logs.json" EventID=4732 TargetSid="S-1-5-32-544"
| table _time Computer SubjectUserName MemberName TargetUserName EventRecordID
```

**Expected rows** — 2

> 🔍 **SOC Analyst Tip** — Check the subject, member and change ticket. Compare the deployment account on FS01 with the change on RDS01.

---

### FW-01 — Denied ports per destination

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny src_zone=WAN
| bin _time span=5m
| stats dc(dest_port) AS ports count AS denies by _time src_ip dest_ip
| where ports>=10
```

**Expected rows** — 3

> 🔍 **SOC Analyst Tip** — Check approved inventory jobs. The nine-port sample at 20:01 UTC should stay below threshold.

---

### SOC-01 — VPN RDP failures across both sources

```spl
(index=main sourcetype="_json" source="*firewall_logs.json" src_zone=VPN action=allow dest_port=3389) OR (index=main sourcetype="_json" source="*windows_logs.json" EventID=4625)
| eval client_port=coalesce(src_port,IpPort), bucket=floor(_time/300)*300
| eventstats min(eval(if(action="allow",_time,null()))) AS allowed_at by bucket src_ip client_port dest_ip
| where EventID=4625 AND _time>=allowed_at AND _time-allowed_at<=5
| stats count AS failures by bucket src_ip dest_ip TargetUserName
| where failures>=8
| rename bucket AS _time
```

**Expected rows** — 1

> 🔍 **SOC Analyst Tip** — Match source IP, client port and destination IP. Each failure must follow a permitted RDP flow by at most five seconds in the same bucket. Verify clock alignment and address translation before reuse.

---

### 🕵️ Investigate the RDS01 timeline

Set the display timezone to UTC for comparison. Start with SOC-01 and follow the user into WIN-02 and WIN-03.

```spl
index=main sourcetype="_json" ((source="*firewall_logs.json" src_ip="10.24.60.102") OR (source="*windows_logs.json" (TargetUserName="r.sen" OR SubjectUserName="r.sen")))
| sort 0 _time
| table _time src_ip src_port IpPort dest_ip action EventID TargetUserName TargetLogonId SubjectUserName SubjectLogonId MemberName
```

Expect 15 permitted sessions, 14 failed logons, one success and one group change. Match the successful logon ID to the group change on RDS01. Check whether adding CORP\ops_temp was authorized before escalating.


<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<a id="task-3"></a>

## <img src="https://media.giphy.com/media/3oKIPEqDGUULpEU0aQ/giphy.gif" width="30"> Task 3 — Schedule and Verify Alerts

### Option 1 — Splunk Web

1. Use an account with search access to the lab index and permission to schedule alerts. Save each validated SPL query via **Save As → Alert** in your lab app.
2. Choose **Scheduled**, cron `*/5 * * * *`, earliest `-10m@m` and latest `-5m@m`. At 13:30 the search covers 13:20 inclusive through 13:25 exclusive.
3. Set **Number of Results > 0**, trigger **Once**, and **Add to Triggered Alerts** with the severity above. Keep external actions off.

### Option 2 — Splunk Enterprise configuration

In a dedicated lab app, merge the five stanzas from [savedsearches.conf](alerts/savedsearches.conf) into `$SPLUNK_HOME/etc/apps/<lab_app>/local/savedsearches.conf`. Back up existing settings first. Avoid duplicate Web alerts. Check the effective configuration with `splunk btool savedsearches list --debug` from the Splunk bin directory. Reload the app configuration or restart your lab instance as appropriate. Confirm all five schedules under **Settings → Searches, reports, and alerts**.

### ✅ Verification

The five-minute delay allows for ingestion. Older uploads will stay outside the scheduled window. To test the scheduler with the historical sample, clone WIN-02 in the lab, use **All time**, keep only the internal tracking action and let it run once. Check **Triggered Alerts** for one result containing r.sen, then disable and remove the test clone. Check job history for permission errors or skipped searches if nothing appears.

Fixed windows can miss activity split across boundaries or arriving more than five minutes late. Tune the window and thresholds against your own baseline. Repeated failures from a service account may reflect an expired credential.

**Rollback** — Disable these five searches in Splunk Web or restore the backed-up app configuration and reload. No outbound notification or blocking action is configured.

[Severity and scheduling settings](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.2/configuration-file-reference/10.2.0-configuration-file-reference/savedsearches.conf) · [Splunk alert configuration reference](https://help.splunk.com/en/splunk-enterprise/alert-and-respond/alerting-manual/10.6/manual-alert-configuration-with-.conf-files/configure-alerts-in-savedsearches.conf)

<img src="https://user-images.githubusercontent.com/73097560/115834477-dbab4500-a447-11eb-908a-139a6edaec5c.gif" width="100%">

<div align="center">

[![Back to Main README](https://img.shields.io/badge/%E2%AC%85_Back_to_Main_README-000000?style=for-the-badge)](README.md)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=2,8,14,20,26&height=80&section=footer" width="100%" />
