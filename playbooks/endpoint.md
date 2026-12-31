# 🛡️ Suspicious script parent

**Trigger** — POWERSHELL-01 · **Owner** — Endpoint response

## 1. Preserve and scope

Preserve script metadata, parent process, user, signing status and launch time. Do not execute the artifact.

```spl
index=main sourcetype="_json" source="*powershell_logs.json" sensor=powershell parent=winword.exe signed=no
| bin _time span=5m
| stats count AS observed values(action) AS evidence by _time user
| where observed>=1
```

## 2. Decide whether to escalate

Compare with document automation and software distribution records. Check adjacent mail and file operations.

## 3. Containment proposal

Ask endpoint staff to restrict the specific process or isolate the endpoint if activity continues. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Verify normal business applications work and repeat launches have ceased.

**Rollback** — Lift the scoped restriction after validating the signed business workflow.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after endpoint response confirms the outcome.

[Playbook index](README.md)
