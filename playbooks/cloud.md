# 🛡️ Cloud audit interruption

**Trigger** — CLOUDTRAIL-03 · **Owner** — Cloud security owner

## 1. Preserve and scope

Save trail name if available, region, principal and last independently delivered audit event.

```spl
index=main sourcetype="_json" source="*cloudtrail_logs.json" sensor=cloudtrail action=StopLogging
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time asset
| where observed>=1
```

## 2. Decide whether to escalate

Check change approvals, identity provider MFA records and alternate logging coverage.

## 3. Containment proposal

Request restoration of delivery and review of newly issued credentials with the cloud owner. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Confirm fresh events arrive in independent storage. Document the start and end of any evidence gap.

**Rollback** — Restore the documented logging configuration. Revalidate dependent services before reopening access.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after cloud security owner confirms the outcome.

[Playbook index](README.md)
