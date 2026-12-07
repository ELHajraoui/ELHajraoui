# Windows Security Log Triage

**Status:** runnable portfolio example generated as a learning exercise, using synthetic data only.

## Purpose

Practice defensive security log analysis with Python. Windows event 4625 represents a failed logon, while 4624 represents a successful logon. The script groups failed logons by account and source address across an exported CSV and identifies groups that reach a configurable review threshold.

## Run locally

Python 3. No third-party packages required.

```bash
python3 triage.py sample.csv --threshold 3
python3 -m unittest -v
```

On Windows, use `py -3` instead of `python3`.

Expected output for the included fictional dataset:

```text
Account | Source | Failed sign-ins
lab-user | 192.0.2.10 | 3
Review candidates only; a count alone does not establish an attack.
```

## Input format

The CSV must contain `event_id`, `username`, and `source_ip`. Normalize these fields from an authorized export before running the script. The sample is not an actual Windows event export; it contains invented accounts and documentation-only addresses.

## Analyst considerations

Counts are calculated across the entire input, not a rolling time window. Review timestamps, logon type, failure reason, expected user activity, and other relevant events before drawing conclusions. Missing source addresses are grouped separately. This is a basic triage exercise, not a SIEM or automated incident response system.

## Reference

[Microsoft Learn — Event 4625: an account failed to log on](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
