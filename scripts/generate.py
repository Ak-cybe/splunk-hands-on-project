"""Generate normalized, fictional audit records. No network or system activity."""
import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

DAY = datetime(2026, 10, 14, tzinfo=timezone.utc)
COUNTRIES = ["India", "Singapore", "Japan", "Germany", "Canada", "Australia", "France", "Brazil"]
# Frequent operations are weighted by position. Fields are normalized across feeds.
PROFILES = {
    "sysmon": ("Sysmon", "process_start network_connect file_create dns_lookup registry_set"),
    "ad": ("Active Directory", "ticket_issued network_logon password_change logon_failure group_read"),
    "powershell": ("PowerShell", "inventory health_check signed_deploy directory_report policy_read"),
    "vpn": ("VPN", "connected disconnected mfa_pass login_failed session_renewed"),
    "edr": ("Endpoint file audit", "file_write file_read file_rename snapshot_created backup_complete"),
    "m365": ("Microsoft 365", "MailItemsAccessed FileAccessed MessageDelivered FileDownloaded TeamsMeeting"),
    "cloudtrail": ("CloudTrail", "GetObject ListBuckets DescribeInstances AssumeRole ConsoleLogin"),
    "suricata": ("Suricata", "tls_flow dns_answer http_flow ssh_flow policy_notice"),
    "dlp": ("DLP", "internal_copy approved_sync mail_attachment print_job usb_blocked"),
}
PEOPLE = ["a.patel", "j.kim", "s.rao", "m.chen", "n.shah", "l.reed", "i.khan", "z.taylor",
          "k.meyer", "p.bose", "t.wong", "r.costa", "b.roy", "d.ito", "c.singh", "v.das"]
PEOPLE += [f"{a}.{b}" for a in ("amir", "tara", "eli", "ina", "vic", "jai", "zoe", "noa")
           for b in ("nair", "hoff", "ray", "park", "chen", "cohen", "bell", "liu")]
CODES = {"process_start": 1, "network_connect": 3, "file_create": 11, "dns_lookup": 22,
         "registry_set": 13, "ticket_issued": 4768, "network_logon": 4624, "logon_failure": 4625,
         "password_change": 4723, "account_lockout": 4740, "admin_added": 4728, "audit_cleared": 1102}


def details(feed, action, n):
    if feed == "sysmon":
        return dict(event_code=CODES[action], image=["teams.exe", "excel.exe", "msedge.exe", "agent.exe"][n % 4],
                    parent="explorer.exe", process_id=1300 + n % 8400, signed="yes")
    if feed == "ad":
        return dict(dc="DC01", event_code=CODES.get(action, 4662), domain="CORP")
    if feed == "powershell":
        return dict(event_code=4104, script=action + ".ps1", signed="yes", parent="management_agent.exe")
    if feed == "vpn":
        return dict(gateway="vpn-hq-01", mfa="denied" if action == "login_failed" else "passed",
                    tunnel_ip="10.24.60." + str(20 + n % 80))
    if feed == "edr":
        return dict(volume="D", process="backup.exe" if "backup" in action else "explorer.exe",
                    file_ext=["xlsx", "docx", "pdf", "csv"][n % 4])
    if feed == "m365":
        return dict(tenant="corp.example", workload="Exchange" if action.startswith(("Mail", "Message", "Inbox")) else
                    "Teams" if action == "TeamsMeeting" else "SharePoint", object_id=f"item-{n:05}")
    if feed == "cloudtrail":
        return dict(region=["ap-south-1", "eu-west-1", "us-east-1"][n % 3],
                    account_id="000000000042", mfa="yes", event_name=action)
    if feed == "suricata":
        return dict(probe="ids-core-01", flow_id=77000000 + n, dest_port={"dns_answer": 53, "http_flow": 80,
                    "ssh_flow": 22}.get(action, 443), dest_ip=f"192.0.2.{n % 180 + 1}", proto="tcp")
    return dict(bytes_out=1024 + n * 37, destination="managed.corp.example", sensitivity="internal")


def timestamp(t):
    return t.isoformat(timespec="milliseconds").replace("+00:00", "Z")


def inject(feeds):
    def add(feed, clock, user, action, asset, risk, count=1, step=3, **extra):
        for i in range(count):
            n = len(feeds[feed]) + 1
            d = dict(ts=timestamp(DAY + timedelta(seconds=clock + step*i)), sensor=feed, user=user,
                     asset=asset, action=action, risk=risk, country="India", src_ip="10.24.4.165")
            d.update(details(feed, action, n))
            d.update(extra)
            if action == "file_rename":
                d["file_id"] = f"doc-{i+101}"
            if action == "dns_query":
                d["query"] = f"record-{i:03}.relay.example"
            feeds[feed].append(d)

    # All evidence is descriptive metadata. No executable samples or commands.
    add("vpn", 47980, "r.sen", "connected", "LT-102", 12, country="Singapore",
        src_ip="198.51.100.202", tunnel_ip="10.24.60.102")
    a = ("n.shah", "FIN-05")
    add("m365", 32423, a[0], "MessageDelivered", a[1], 18, sender="billing@invoice.example",
        spf="fail", link_domain="invoice.example", object_id="msg-247", src_ip="10.24.4.24")
    add("m365", 32489, a[0], "LinkClicked", a[1], 32, link_domain="invoice.example",
        object_id="msg-247", workload="Exchange", src_ip="10.24.4.24")
    add("sysmon", 32494, a[0], "process_start", a[1], 35, parent="winword.exe",
        image="powershell.exe", src_ip="10.24.4.24")
    add("powershell", 32496, a[0], "script_block", a[1], 30, parent="winword.exe", signed="no",
        script="invoice_review.ps1", src_ip="10.24.4.24")
    add("m365", 32572, a[0], "InboxRuleCreated", a[1], 45, forwarding="external", src_ip="10.24.4.24")
    add("edr", 40510, "svc_index", "file_rename", "FS02", 22, 46, 1.4, file_ext="locked", process="unknown.exe")
    add("edr", 40590, "svc_index", "canary_write", "FS02", 65, process="unknown.exe", file_ext="txt")
    add("edr", 40609, "svc_index", "snapshot_removed", "FS02", 50, process="unknown.exe")
    add("powershell", 40621, "svc_index", "bulk_file_change", "FS02", 40, signed="no")
    add("dlp", 57635, "p.bose", "external_upload", "HR-10", 28, 6, 12, bytes_out=92000000,
        destination="drop.example", sensitivity="restricted", src_ip="10.24.4.29")
    add("dlp", 57735, "p.bose", "usb_copy", "HR-10", 40, bytes_out=80000000, sensitivity="restricted",
        destination="USB-77", src_ip="10.24.4.29")
    add("sysmon", 64833, "svc_web", "network_connect", "WEB01", 30, dest_ip="203.0.113.222",
        dest_port=53, image="worker.exe", src_ip="10.24.8.11")
    add("suricata", 64834, "svc_web", "dns_query", "WEB01", 15, 35, 4, dest_ip="203.0.113.222",
        src_ip="10.24.8.11", dest_port=53, proto="udp", rrtype="TXT")
    add("suricata", 64985, "svc_web", "ids_alert", "WEB01", 40, signature="Unusual DNS volume",
        src_ip="10.24.8.11", dest_ip="203.0.113.222", dest_port=53, proto="udp")
    for t, act in [(68410, "ConsoleLogin"), (68441, "CreateAccessKey"), (68541, "StopLogging")]:
        add("cloudtrail", t, "ops.audit", act, "AWS-PROD", 48, region="eu-west-1", country="France",
            src_ip="198.51.100.224", mfa="no")
    add("ad", 79217, "adm.ops", "admin_added", "DC01", 55, member="ops_temp", group_name="Domain Admins")
    add("sysmon", 79245, "adm.ops", "file_create", "DC01", 30, file_area="scheduled_tasks", image="svchost.exe")
    add("powershell", 79288, "adm.ops", "scheduled_task", "DC01", 38, signed="no")
    add("ad", 79324, "adm.ops", "audit_cleared", "DC01", 64)
    add("ad", 28808, "svc_print", "account_lockout", "DC02", 15, 4, 32, dc="DC02")
    add("vpn", 28809, "svc_print", "login_failed", "LT-110", 12, 9, 13, tunnel_ip="unassigned",
        src_ip="192.0.2.238")
    for j, country in enumerate(("Canada", "Japan")):
        add("vpn", 36023 + j*90, "travel.test", "connected", "LT-144", 14,
            country=country, src_ip=f"192.0.2.{240+j}", tunnel_ip="10.24.60.144")
    add("dlp", 50300, "qa.export", "external_upload", "QA01", 9, 2, 22,
        bytes_out=100000000, destination="partner.example", sensitivity="internal")
    add("suricata", 33900, "svc_sync", "tls_flow", "SYNC01", 12, 14, 10, dest_ip="203.0.113.222")
    add("vpn", 80530, "adm.ops", "connected", "LT-11", 30, is_admin="yes",
        src_ip="198.51.100.235", tunnel_ip="10.24.60.115", shift="off_hours")


def generate(folder, seed=2120):
    rng = random.Random(seed)
    feeds = {k: [] for k in PROFILES}
    inject(feeds)
    for feed, rows in feeds.items():
        choices = PROFILES[feed][1].split()
        for n in range(len(rows), 10000):
            i = rng.randrange(len(PEOPLE))
            country = COUNTRIES[i % 8]
            t = rng.triangular(6, 21, 13) if rng.random() < .8 else rng.uniform(0, 23.999)
            action = rng.choices(choices, [44, 25, 16, 9, 6])[0]
            risk = rng.randint(1, 6) if action not in ("login_failed", "logon_failure", "policy_notice", "usb_blocked") else rng.randint(8, 13)
            asset = {4: "FIN-05", 9: "HR-10"}.get(i, f"LT-{i+20:03}")
            row = dict(ts=timestamp(DAY + timedelta(hours=t)), sensor=feed, user=PEOPLE[i],
                       asset=asset, action=action, country=country, risk=risk,
                       src_ip=("192.0.2." if feed in ("vpn", "cloudtrail") else "10.24.4.") + str(20+i))
            row.update(details(feed, action, i if feed == "vpn" else n+1))
            if feed == "suricata" and action == "dns_answer":
                row["proto"] = "udp"
            rows.append(row)
        rows.sort(key=lambda e: e["ts"])
        with (folder / f"{feed}_logs.json").open("x", encoding="utf8", newline="\n") as out:
            for i, e in enumerate(rows, 1):
                e["record_id"] = f"{feed.upper()}-{i:05}"
                out.write(json.dumps(e, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seed", type=int, default=2120)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if any((args.output / f"{key}_logs.json").exists() for key in PROFILES):
        parser.error("Choose a directory without generated feeds.")
    generate(args.output, args.seed)
