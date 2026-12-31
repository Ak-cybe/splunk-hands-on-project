# 🛡️ Restricted transfer

**Trigger** — DLP-01 · **Owner** — Data protection lead

## 1. Preserve and scope

Capture policy decisions, object references, destination ownership and byte counts. Avoid copying sensitive content into tickets.

```spl
index=main sourcetype="_json" source="*dlp_logs.json" sensor=dlp action=external_upload
| bin _time span=5m
| stats sum(bytes_out) AS observed values(action) AS evidence by _time user
| where observed>=300000000
```

## 2. Decide whether to escalate

Check transfer approval, data classification and whether retries duplicate previous bytes.

## 3. Containment proposal

Ask the owner to suspend only the unapproved transfer route. Preserve audit and device custody records. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Verify destination access, retention obligations and any remaining copies with the privacy team.

**Rollback** — Restore the approved workflow and document residual exposure.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after data protection lead confirms the outcome.

[Playbook index](README.md)
