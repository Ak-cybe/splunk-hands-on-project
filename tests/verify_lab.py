"""Offline fixture and consistency checks. No Splunk connection required."""
from collections import Counter, defaultdict
from configparser import ConfigParser
from datetime import datetime
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def events(name):
    data = [json.loads(line) for line in read(f"data/{name}_logs.json").splitlines()]
    for event in data:
        stamp = datetime.fromisoformat(event["ts"].replace("Z", "+00:00"))
        event["time"] = stamp.timestamp()
        event["bucket"] = int(event["time"] // 300)
    return data


def check_queries():
    for name, guide in [("windows", "WINDOWS_EVENT_LOG_ANALYSIS.md"),
                        ("firewall", "FIREWALL_LOG_ANALYSIS.md")]:
        root = ET.parse(ROOT / f"xml/{name}_dashboard.xml")
        searches = root.findall("./row/panel/*/search")
        assert len(searches) == 9
        for search in searches:
            query = search.findtext("query")
            field = "Computer" if name == "windows" else "src_ip"
            assert query.replace(f" {field}=$focus|s$", "") in read(guide)
            for bound in ("earliest", "latest"):
                assert search.findtext(bound) == f"$time_range.{bound}$"

    config = ConfigParser(interpolation=None)
    config.read_string(read("alerts/savedsearches.conf"))
    spl = re.findall(r"```spl\n(.*?)\n```", read("AUTOMATED_ALERT_RULES.md"), re.S)
    assert len(config.sections()) == 5 and len(spl) == 6
    for rule, query in zip(config.sections(), spl):
        stanza = config[rule]
        assert stanza["search"] == query.replace("\n", " ")
        assert stanza["enableSched"] == stanza["alert.track"] == "1"
        assert stanza["cron_schedule"] == "*/5 * * * *"
        assert stanza["dispatch.earliest_time"] == "-10m@m"
        assert stanza["dispatch.latest_time"] == "-5m@m"
        assert stanza["quantity"] == "0" and stanza["relation"] == "greater than"
    print("18 dashboard queries and 5 schedules match the guides.")


def check_data():
    windows, firewall = events("windows"), events("firewall")
    assert Counter(e["EventID"] for e in windows) == {4624: 2692, 4625: 303, 4740: 3, 4732: 2}
    assert Counter(e["action"] for e in firewall) == {"allow": 4020, "deny": 980}
    assert len({e["session_id"] for e in firewall}) == 5000
    assert len({(e["Computer"], e["EventRecordID"]) for e in windows}) == 3000

    ports = defaultdict(set)
    allowed = {}
    for e in firewall:
        key = (e["bucket"], e["src_ip"], e["dest_ip"])
        if e["action"] == "deny" and e["src_zone"] == "WAN":
            ports[key].add(e["dest_port"])
        if e["action"] == "allow" and e["src_zone"] == "VPN" and e["dest_port"] == 3389:
            client = key + (e["src_port"],)
            allowed[client] = min(e["time"], allowed.get(client, float("inf")))

    failures = defaultdict(list)
    first_success = {}
    changes = []
    correlated = Counter()
    for e in windows:
        if e["EventID"] == 4732 and e["TargetSid"] == "S-1-5-32-544":
            changes.append(e)
        if e["EventID"] not in (4624, 4625):
            continue
        key = (e["bucket"], e["src_ip"], e["TargetUserName"], e["Computer"])
        if e["EventID"] == 4624:
            first_success.setdefault(key, e["time"])
        else:
            failures[key].append(e["time"])
            flow = (e["bucket"], e["src_ip"], e["dest_ip"], e["IpPort"])
            if 0 <= e["time"] - allowed.get(flow, 0) <= 5:
                correlated[flow[:3] + (e["TargetUserName"],)] += 1

    bursts = [len(times) for times in failures.values() if len(times) >= 8]
    followups = [key[2] for key, times in failures.items()
                 if sum(t < first_success.get(key, 0) for t in times) >= 8]
    spread = [len(values) for values in ports.values() if len(values) >= 10]
    matched = [(key[-1], n) for key, n in correlated.items() if n >= 8]
    assert sorted(bursts) == [9, 10, 11, 14]
    assert followups == ["r.sen"] and len(changes) == 2
    assert sorted(spread) == [18, 26, 33]
    assert matched == [("r.sen", 14)]
    session = next(e for e in windows if e["EventID"] == 4624 and e["TargetUserName"] == "r.sen")
    assert any(e.get("SubjectLogonId") == session["TargetLogonId"]
               and e["Computer"] == session["Computer"] and e["time"] > session["time"]
               for e in changes)
    print("8,000 records verified. Expected WIN-01/02/03, FW-01, SOC-01 rows: 4, 1, 2, 3, 1.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O to enable checks.")
    check_queries()
    check_data()
