"""Build the SOC Lab .spl from versioned XML, lookup tables and alert definitions."""
import gzip
import io
import re
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = "soc_analyst_lab"
TARGET = ROOT / "splunk-app" / f"{APP}-2.0.0.spl"
GROUPS = {
    "Overview": ["executive", "coverage"],
    "Endpoints": ["windows", "sysmon", "ad", "powershell", "edr"],
    "Network": ["firewall", "suricata", "vpn", "dns", "dhcp", "tunnel"],
    "Services": ["ssh", "web_traffic", "smtp", "ftp", "dlp"],
    "Cloud": ["guardduty", "m365", "cloudtrail"],
}
CONF = """[install]
is_configured = 1
state = enabled

[ui]
is_visible = 1
label = SOC Analyst Lab

[launcher]
author = Amresh Kumar
description = Synthetic investigations, dashboards and detection labs.
version = 2.0.0

[package]
id = soc_analyst_lab
"""
META = """[]
access = read : [ * ], write : [ admin ]
export = none
"""


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig").strip() + "\n"


def sources():
    files = {"default/app.conf": CONF, "metadata/default.meta": META}
    nav = ["<nav>"]
    for label, keys in GROUPS.items():
        nav.append(f'  <collection label="{label}">')
        for key in keys:
            name = f"{key}_dashboard"
            default = ' default="true"' if key == "executive" else ""
            nav.append(f'    <view name="{name}"{default}/>')
            files[f"default/data/ui/views/{name}.xml"] = read(f"xml/{name}.xml")
        nav.append("  </collection>")
    nav.extend(['  <view name="search"/>', '  <view name="alerts"/>', "</nav>"])
    files["default/data/ui/nav/default.xml"] = "\n".join(nav) + "\n"
    rules = read("alerts/savedsearches.conf") + "\n" + read("detections/savedsearches.conf")
    files["default/savedsearches.conf"] = re.sub(r"(?m)^disabled = 0$", "disabled = 1", rules)
    for csv in sorted((ROOT / "lookups").glob("*.csv")):
        files["lookups/" + csv.name] = read(csv)
    return files


def build(path=TARGET):
    with path.open("wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.USTAR_FORMAT) as archive:
            for name, text in sorted(sources().items()):
                content = text.encode("utf8")
                member = tarfile.TarInfo(APP + "/" + name)
                member.size = len(content)
                member.mode = 0o644
                archive.addfile(member, io.BytesIO(content))


if __name__ == "__main__":
    build()
    print(TARGET)
