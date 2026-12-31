# ✅ Verification plan

Run these checks at the repository root with Python 3.11 or newer and the standard library.

```console
python tests/verify_lab.py
python tests/verify_v2.py
```

The first test checks the Windows and firewall fixtures, five rule expectations and guide queries. The second parses XML and configuration, checks the .spl against source files, regenerates the nine feeds in a temporary directory, evaluates the documented filters and aggregates in Python, checks the evidence index and exercises replay across UTC midnight.

| Live lab check | Expected baseline | Observed in Splunk |
|---|---|---|
| Import catalog lookups | Coverage lists 27 rules and 18 techniques | Pending |
| One copy per new feed | 90,000 events and four user risk clusters | Pending |
| Open every Classic view | No XML warnings or missing lookups | Pending |
| Run historical alert SPL | Results in the two detection guides | Pending |
| Replay 13:20 UTC with WIN-02 | One matching user in the scheduled job | Pending |
| DLP negative control | qa.export stays below 300 MB | Pending |

For each live run, record Splunk version, time range, counts and a redacted screenshot. Offline checks do not execute the SPL engine or simulate indexing permissions. A positive fixture only demonstrates the specific scenario. Precision and recall on production traffic are unknown.

## Regression notes

The initial Suricata generator reused the sensor field for the appliance ID. That prevented normalized sensor filtering. The corrected fixture keeps the appliance name in probe and the test checks the feed name on every record. The original SSH and Apache views also referenced absent filenames. The test resolves JSON sources against the bundled data directory.
