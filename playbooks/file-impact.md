# 🛡️ Rapid file impact

**Trigger** — EDR-01 · **Owner** — Incident commander and storage owner

## 1. Preserve and scope

Collect process identity, changed file IDs, canary state and independent snapshot inventory.

```spl
index=main sourcetype="_json" source="*edr_logs.json" sensor=edr action=file_rename file_ext=locked
| bin _time span=5m
| stats dc(file_id) AS observed values(action) AS evidence by _time asset
| where observed>=25
```

## 2. Decide whether to escalate

Compare write rate with backup schedules. Escalate continued unexplained changes immediately.

## 3. Containment proposal

Seek authorization to isolate affected systems while preserving access to recovery infrastructure. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Restore copies into a clean test location. Confirm file integrity, application access and stable write rates.

**Rollback** — Reconnect in stages after owner sign-off. Pause restoration on fresh alerts.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after incident commander and storage owner confirms the outcome.

[Playbook index](README.md)
