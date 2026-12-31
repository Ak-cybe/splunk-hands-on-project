# 🛡️ Remote access

**Trigger** — WIN-02 · **Owner** — Identity operations

## 1. Preserve and scope

Correlate VPN lease, permitted firewall flow, Windows client port and session ID. Distinguish an allowed packet from a completed logon.

```spl
index=main sourcetype="_json" source="*windows_logs.json" (EventID=4624 OR EventID=4625)
| eval bucket=floor(_time/300)*300
| eventstats min(eval(if(EventID=4624,_time,null()))) AS first_ok by bucket src_ip TargetUserName Computer
| where EventID=4625 AND _time<first_ok
| stats count AS failures by bucket src_ip TargetUserName Computer first_ok
| where failures>=8
| rename first_ok AS _time
```

## 2. Decide whether to escalate

Verify the operator and original source through a trusted channel. Escalate if the group change lacks approval.

## 3. Containment proposal

Request session revocation and temporary account restrictions. Check service dependencies first. Record explicit owner approval, scope and expiry before a change.

## 4. Recovery checks

Compare group membership with its approved baseline and confirm the owner can authenticate with MFA.

**Rollback** — Restore access through the identity owner when the session is validated.

## 5. Handoff

Record UTC timestamps, evidence IDs, scope, decision, approver, verification result and unresolved questions. Close only after identity operations confirms the outcome.

[Playbook index](README.md)
