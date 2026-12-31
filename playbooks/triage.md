# 🛡️ Cross-source risk

**Trigger** — RISK-01 · **Owner** — SOC shift lead

## 1. Preserve and scope

Record the contributing actions, raw counts and participating sensors. Check duplicate ingestion and clock alignment.

```spl
index=main sourcetype="_json" (source="*sysmon_logs.json" OR source="*ad_logs.json" OR source="*powershell_logs.json" OR source="*vpn_logs.json" OR source="*edr_logs.json" OR source="*m365_logs.json" OR source="*cloudtrail_logs.json" OR source="*suricata_logs.json" OR source="*dlp_logs.json") sensor=* risk>=15
| bin _time span=5m
| stats sum(risk) AS score dc(sensor) AS feeds values(action) AS evidence by _time user
| where score>=80 AND feeds>=2
```

## 2. Decide whether to escalate

Determine whether a shared service identity explains the score. Confirm the same asset or session before linking records.

## 3. Containment proposal

Route confirmed concerns to the appropriate owner. Never isolate on a numeric score alone. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Review adjacent buckets, duplicate records and recurrence after the owner responds.

**Rollback** — Reverse temporary routing changes and document threshold adjustments with evidence.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after soc shift lead confirms the outcome.

[Playbook index](README.md)
