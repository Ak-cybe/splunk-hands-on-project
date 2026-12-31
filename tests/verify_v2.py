"""Offline integrity and reference checks for the 2.0 lab. Run with Python 3.11+."""
import configparser
import csv
import json
import re
import shlex
import sys
import tarfile
import tempfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate
import package_app
import replay


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def records(path):
    text = read(path)
    if text.lstrip().startswith("["):
        return json.loads(text)
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def parse(text):
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(text)
    return config


def dashboards():
    views = list((ROOT / "xml").glob("*.xml"))
    assert len(views) == 21
    panels = 0
    for path in views:
        view = ET.parse(path).getroot()
        assert view.attrib == {"version": "1.1", "theme": "dark"}, path
        tokens = {t.get("token") for t in view.findall("./fieldset/input")}
        assert view.findtext("label") and view.findall("./row/panel")
        for search in view.findall(".//search"):
            panels += 1
            query = search.findtext("query")
            assert query and 'classification="Suspicious"' not in query
            for file in re.findall(r'source="\*?([^"]+\.json)"', query):
                assert (ROOT / "data" / file).exists(), file
            for key in re.findall(r"\$(\w+)(?:\|s)?\$", query):
                assert key in tokens, (path, key)
            if "time_range" in tokens:
                assert view.findtext("./fieldset/input/default/earliest") == "0"
                for bound in ("earliest", "latest"):
                    assert search.findtext(bound) == f"$time_range.{bound}$"
            else:
                assert query.startswith("| inputlookup soc_coverage.csv")
    print(f"{len(views)} XML dashboards and {panels} panel searches checked.")


def package():
    files = package_app.sources()
    with tarfile.open(package_app.TARGET, "r:gz") as archive:
        assert len(archive.getmembers()) == len(files)
        for name, content in files.items():
            item = archive.getmember(package_app.APP + "/" + name)
            assert item.isfile() and archive.extractfile(item).read() == content.encode(), name
    nav = ET.fromstring(files["default/data/ui/nav/default.xml"])
    actual = {e.get("name") for e in nav.findall(".//collection/view")}
    assert actual == {p.stem for p in (ROOT / "xml").glob("*.xml")}
    config = parse(files["default/savedsearches.conf"])
    assert len(config.sections()) == 33
    for name in config.sections():
        rule = config[name]
        assert rule["disabled"] == rule["alert.track"] == rule["enableSched"] == "1"
        assert rule["cron_schedule"] == "*/5 * * * *"
        assert (rule["dispatch.earliest_time"], rule["dispatch.latest_time"]) == ("-10m@m", "-5m@m")
        assert rule["quantity"] == "0" and rule["relation"] == "greater than"
        assert not any(key.startswith("action.") for key in rule)
    print("App matches source files. All 33 packaged alerts disabled.")


def bucket(e):
    return int(datetime.fromisoformat(e["ts"]).timestamp()) // 300


def measure(rows, query):
    """Reference evaluation of the limited filter and aggregate grammar used by 27 rules."""
    search, binning, stats, condition = query.split(" | ")
    assert binning == "bin _time span=5m"
    terms = [pair.split("=", 1) for pair in shlex.split(search) if pair.split("=")[0]
             not in ("index", "sourcetype", "source")]
    agg, group = stats.split()[1], stats.split()[-1]
    threshold = int(condition.split(">=")[-1])
    groups = defaultdict(list)
    for row in rows:
        if all(k in row and (v == "*" or str(row[k]) == v) for k, v in terms):
            groups[bucket(row), row[group]].append(row)
    results = []
    for (_, who), items in groups.items():
        if agg == "count":
            value = len(items)
        elif agg.startswith("dc("):
            value = len({e[agg[3:-1]] for e in items})
        else:
            assert agg == "sum(bytes_out)"
            value = sum(e["bytes_out"] for e in items)
        if value >= threshold:
            results.append((who, value))
    return results


def analytics(folder):
    lookup = list(csv.DictReader(read("lookups/soc_coverage.csv").splitlines()))
    assert len(lookup) == len({r["rule_id"] for r in lookup}) == 27
    assert len({r["technique"] for r in lookup}) == 18
    rules = parse(read("detections/savedsearches.conf"))
    doc = read("detections/README.md")
    assert len(rules.sections()) == 28
    generate.generate(folder)
    expected = [1, 1, 1, 1, 4, 1, 1, 1, 1, 9, 2, 1, 46, 1, 1, 1, 1, 1, 1, 1, 1, 35, 1, 14, 552000000, 1, 6]
    risk = defaultdict(list)
    for k in generate.PROFILES:
        file = f"{k}_logs.json"
        rows = records("data/" + file)
        assert rows == records(folder / file), file
        assert len(rows) == len({e["record_id"] for e in rows}) == 10000
        assert all(e["sensor"] == k and e["ts"].startswith("2026-10-14T") for e in rows)
        for e in rows:
            if e["risk"] >= 15:
                risk[bucket(e), e["user"]].append(e)
        for i, r in enumerate(lookup):
            if r["sensor"] != k:
                continue
            name = f"SOC Lab - {r['rule_id']} - {r['title']}"
            query = rules[name]["search"]
            assert query in doc.replace("\n", " ") and f'source="*{file}"' in query
            assert r["severity"] == rules[name]["alert.severity"]
            hits = measure(rows, query)
            assert len(hits) == 1 and hits[0][1] == expected[i], (name, hits)
            # Exclude the positive entity. Baseline and below-threshold groups must stay quiet.
            group = query.split(" | ")[2].split()[-1]
            assert not measure([e for e in rows if e[group] != hits[0][0]], query)
    scores = Counter()
    for (_, user), events in risk.items():
        score = sum(e["risk"] for e in events)
        if score >= 80 and len({e["sensor"] for e in events}) >= 2:
            scores[user] += score
    assert scores == {"svc_index": 1167, "svc_web": 595, "adm.ops": 187, "n.shah": 160}
    assert rules[rules.sections()[-1]]["search"] in doc.replace("\n", " ")
    print("90,000 repeatable events. 27 positive groups, 27 negative controls and four risk clusters.")


def foundation():
    ssh = Counter(e["event_type"] for e in records("data/ssh_logs_new.json"))
    assert sorted(ssh.values()) == [286, 303, 305, 306]
    apache = records("data/apache_logs.json")
    assert len(apache) == 2000 and any(200 <= int(e["status"]) < 300 for e in apache)
    assert any(e["msg_type"] == "NAK" for e in records("data/dhcp_logs.json"))
    assert any(e["qtype_name"] == "TXT" for e in records("data/dns_logs.json"))
    assert any(e["attachment_type"] in (".exe", ".js") for e in records("data/smtp_logs.json"))
    assert any(e["command"] in ("STOR", "RETR") and e["file_size"] > 2000000
               for e in records("data/ftp_logs.json"))
    assert any(e["severityLabel"] == "HIGH" for e in records("data/guardduty_findings.json"))
    assert any(e["duration"] > 25 and e["orig_bytes"] > 400000 for e in records("data/tunnel_logs.json"))


def evidence():
    sources = set()
    counts = {}
    for path in (ROOT / "data").glob("*.json"):
        rows = records(path)
        counts[path.stem] = len(rows)
        for e in rows:
            key = e.get("record_id") or e.get("EventRecordID") or e.get("session_id")
            if key:
                sources.add((e["ts"], path.stem.removesuffix("_logs"), str(key)))
    assert sum(counts.values()) == 107700 and len(counts) == 19
    for i, expected in enumerate([32, 5, 49, 7, 37, 3, 4], 1):
        case = f"INC-{i:03}"
        rows = list(csv.DictReader(read(f"investigations/{case}.csv").splitlines()))
        assert len(rows) == expected
        assert all((r["utc"], r["feed"], r["record"]) in sources for r in rows)
        assert f"**{expected} rows**" in read(f"incident-reports/{case}.md")
    assert read("threat-hunting/README.md").count("```spl\n") == 51
    assert len(list((ROOT / "playbooks").glob("*.md"))) == 11
    for path in ROOT.rglob("*.md"):
        for href in re.findall(r"\]\(([^)\s]+)\)", read(path)):
            if not href.startswith(("http:", "https:", "#", "mailto:")):
                assert (path.parent / href.split("#")[0]).exists(), (path, href)
    print("107,700 records, 7 evidence trails, 51 hunts, 10 playbooks and local links checked.")


def main():
    dashboards()
    package()
    foundation()
    evidence()
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        analytics(folder)
        now = datetime(2026, 12, 23, 0, 2, tzinfo=timezone.utc)
        count, anchor = replay.replay(folder / "copy", replay.window("13:20"), now)
        assert count == 981 and anchor.isoformat() == "2026-12-22T23:55:00+00:00"
        for p in (folder / "copy").glob("*.json"):
            assert all(e["ts"].startswith("2026-12-22T23:5") and e["ts"][15] in "56789" for e in records(p))
        print("Five-minute replay checked across UTC midnight.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    main()
