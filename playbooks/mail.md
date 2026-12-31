# 🛡️ Suspicious mail

**Trigger** — M365-01 · **Owner** — Messaging operations

## 1. Preserve and scope

Capture object ID, headers, sender validation, recipients, clicks and forwarding changes without opening links.

```spl
index=main sourcetype="_json" source="*m365_logs.json" sensor=m365 action=MessageDelivered spf=fail link_domain=*
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

## 2. Decide whether to escalate

Ask whether the recipient expected this invoice. Check endpoint activity within the same minute.

## 3. Containment proposal

Request quarantine of matching messages and review of forwarding rules. Preserve originals for review. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Confirm delivery scope, remove approved exceptions from the case and monitor fresh rule creation.

**Rollback** — Release verified legitimate mail and restore documented forwarding settings.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after messaging operations confirms the outcome.

[Playbook index](README.md)
