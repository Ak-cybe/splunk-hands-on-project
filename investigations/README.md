# 🕵️ Incident investigations

[Lab home](../README.md) · [Reports](../incident-reports/README.md) · [Response playbooks](../playbooks/README.md)

Use the 14 October 2026 synthetic fixtures. Select **All time**. Try the question before opening the report. All times use UTC. Keep any real response decision with the authorized owner.

### INC-001 — Remote desktop and local group change

Start with **r.sen** on **RDS01** at 13:19:40.000 UTC. Check whether the account holder requested access and whether the help desk approved the addition. A permitted connection alone does not confirm authentication.

[Evidence index](INC-001.csv) · [Review findings](../incident-reports/INC-001.md)

### INC-002 — Invoice link and mailbox forwarding

Start with **n.shah** on **FIN-05** at 09:00:23.000 UTC. Compare the mail object ID on delivery and click. Check who created the forwarding rule and whether a message was actually forwarded.

[Evidence index](INC-002.csv) · [Review findings](../incident-reports/INC-002.md)

### INC-003 — File impact on a shared volume

Start with **svc_index** on **FS02** at 11:15:10.000 UTC. Compare sample files against an immutable backup. Confirm actual loss of readability and which restore points remain.

[Evidence index](INC-003.csv) · [Review findings](../incident-reports/INC-003.md)

### INC-004 — Restricted data movement

Start with **p.bose** on **HR-10** at 16:00:35.000 UTC. Verify destination ownership and object identities. The recorded amounts may represent repeated copies of the same data.

[Evidence index](INC-004.csv) · [Review findings](../incident-reports/INC-004.md)

### INC-005 — Unusual DNS channel

Start with **svc_web** on **WEB01** at 18:00:33.000 UTC. Compare the worker destination with the approved resolver list and inspect retained DNS metadata. The flow reference is a normalized observation.

[Evidence index](INC-005.csv) · [Review findings](../incident-reports/INC-005.md)

### INC-006 — Cloud audit interruption

Start with **ops.audit** on **AWS-PROD** at 19:00:10.000 UTC. Compare the principal and region across all three records. Check independent audit delivery for missing events or an unsuccessful API call.

[Evidence index](INC-006.csv) · [Review findings](../incident-reports/INC-006.md)

### INC-007 — Directory privilege and audit changes

Start with **adm.ops** on **DC01** at 22:00:17.000 UTC. Compare the domain change with approved tickets. The member name also appears in case 1. Verify the SID before asserting common identity.

[Evidence index](INC-007.csv) · [Review findings](../incident-reports/INC-007.md)
