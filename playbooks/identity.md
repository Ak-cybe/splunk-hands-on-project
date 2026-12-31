# 🛡️ Privileged group changes

**Trigger** — AD-01 · **Owner** — Directory services

## 1. Preserve and scope

Capture actor, member SID where available, group scope, controller, task history and forwarded security records.

```spl
index=main sourcetype="_json" source="*ad_logs.json" sensor=ad action=admin_added group_name="Domain Admins"
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

## 2. Decide whether to escalate

Compare against just-in-time access and maintenance tickets. Validate every member by identifier.

## 3. Containment proposal

Request removal of unapproved grants after checking emergency access and dependent workloads. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Compare membership across controllers and confirm audit forwarding has resumed.

**Rollback** — Restore approved membership from the access register and verify directory replication.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after directory services confirms the outcome.

[Playbook index](README.md)
