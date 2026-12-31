# 🛡️ Denied port spread

**Trigger** — FW-01 · **Owner** — Firewall administrator

## 1. Preserve and scope

Capture source, destination, distinct ports, rule names and policy decisions in one window.

```spl
index=main sourcetype="_json" source="*firewall_logs.json" action=deny src_zone=WAN
| bin _time span=5m
| stats dc(dest_port) AS ports count AS denies by _time src_ip dest_ip
| where ports>=10
```

## 2. Decide whether to escalate

Check approved assessment schedules and any allowed sessions to the same destination.

## 3. Containment proposal

Review exposure with the service owner before proposing temporary ingress restrictions. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Confirm approved traffic still succeeds and investigate unexpected permitted flows.

**Rollback** — Restore the previous policy revision if a dependency fails.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after firewall administrator confirms the outcome.

[Playbook index](README.md)
