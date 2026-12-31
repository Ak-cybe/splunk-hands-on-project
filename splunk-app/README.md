# 📦 SOC Analyst Lab 2.0 for Splunk Enterprise

[Download the app](soc_analyst_lab-2.0.0.spl) · [Sample data](../data/README.md) · [Validation](../tests/README.md)

The package contains 21 Classic views, 33 disabled alerts, app navigation and three CSV lookups. The search head needs access to the lab index. No scripts, credentials, external actions or sample events are installed by the package.

## Installation

1. Choose a dedicated Splunk Enterprise lab with Classic Simple XML support. Back up an existing app named `soc_analyst_lab` before upgrading. Use a lab administrator for installation.
2. In **Apps → Manage Apps → Install app from file**, choose the downloaded .spl archive. Follow any restart prompt. Open **SOC Analyst Lab**. Check the Coverage view first. It reads the bundled CSV and should show 27 mapped rules.
3. [Load sample data](../data/README.md) separately. Open **Overview → SOC Executive Overview**. With all nine new sources and the original timestamps, expect 90,000 normalized events and four risk clusters. The remaining sources have their own dashboards.
4. Under **Settings → Searches, reports, and alerts**, filter by the app. Check sharing, owner permissions and schedules. Leave schedules disabled until you have checked the historical SPL. Avoid installing duplicate loose stanzas.

## First live check

Select the scheduled rule **WIN-02** and confirm the search owner has permission to schedule searches. Use the five-minute replay in the [data guide](../data/README.md). Check job history, the time bounds and **Triggered Alerts** after the next run. Disable the rule after the exercise. A successful offline test does not verify Splunk scheduling.

If a search returns zero, compare the source file name, host and sourcetype with its guide. Check that the time field is parsed correctly. For the executive view, check lookup visibility in this app. The coverage view only needs the catalog lookup.

## Rollback and rebuild

Disable any activated schedules, back up local changes, disable the app and revert to the prior app version with administrator approval. Indexed events remain separate. Rebuild from the repository root with `python scripts/package_app.py` and run `python tests/verify_v2.py` using Python 3.11+. The archive is a gzip-compressed tar file built from the versioned XML, lookups and configuration. It has not been AppInspect certified or tested on a running search head.

[Splunk app configuration reference](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/9.4/configuration-file-reference/9.4.19-configuration-file-reference/app.conf) · [Back to README](../README.md)
