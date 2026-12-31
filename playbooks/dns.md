# 🛡️ DNS anomaly

**Trigger** — SURICATA-01 · **Owner** — Network operations

## 1. Preserve and scope

Record the worker, source, resolver, query type and distinct names. Compare the Sysmon network event with IDS timestamps.

```spl
index=main sourcetype="_json" source="*suricata_logs.json" sensor=suricata rrtype=TXT
| bin _time span=5m
| stats dc(query) AS observed values(action) AS evidence by _time asset
| where observed>=20
```

## 2. Decide whether to escalate

Check permitted resolvers and application validation jobs. Determine whether other hosts share the pattern.

## 3. Containment proposal

Request a narrowly scoped DNS policy change if the destination is unapproved. Check resolution dependencies. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Test normal service discovery and compare the next observation window to baseline.

**Rollback** — Restore the previous resolver policy if legitimate application resolution breaks.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after network operations confirms the outcome.

[Playbook index](README.md)
