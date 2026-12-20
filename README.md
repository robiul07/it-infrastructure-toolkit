# IT Infrastructure Toolkit

Practical learning projects for data center operations, networking, systems administration and defensive security. Built with Python 3.10+ and SQLite using fictional lab data only.

## Project overview

| Project | What it demonstrates |
|---|---|
| [Asset inventory](inventory.py) | Asset registration, lifecycle status, SQLite queries |
| [IPv4 configuration checker](network.py) | Subnetting, gateway validation, troubleshooting |
| [System health monitor](health.py) | Read-only disk capacity and system information |
| [Authentication log analyzer](log_analyzer.py) | CSV parsing, failed-login review thresholds |
| [Virtual network lab](network-lab.md) | An isolated DHCP/DNS and troubleshooting exercise |

## Quick start

No third-party dependencies. Clone the repository, open a terminal in its directory and run:

```bash
python inventory.py add ASSET-001 Server R01 --status stock
python inventory.py update ASSET-001 deployed
python inventory.py list
python inventory.py summary
python network.py 192.0.2.10/24 192.0.2.1
python health.py --path .
python log_analyzer.py sample_auth.csv
python -m unittest -v
```

Use `python3` if that is the command available on your system.

## Example outputs

```text
TAG | TYPE | RACK | STATUS
ASSET-001 | Server | R01 | deployed
deployed: 1

Valid events: 5 | Ignored rows: 0
REVIEW: lab-user-02 — 3 failed logins
```

## Design and limitations

- Inventory uses parameterized SQL and rejects duplicate tags. Data is stored locally.
- The IPv4 tool validates configuration mathematically; it does not scan or prove connectivity.
- The health monitor is a point-in-time local snapshot, not remote monitoring.
- The log analyzer summarizes a provided file; an alert calls for investigation, not proof of compromise.
- The network lab is a guided exercise to complete and document independently.

## About this portfolio

Created as AI-assisted learning material for Robiul Hossen's IT and cybersecurity portfolio. The examples are independent practice, not employer systems or evidence of professional production experience. Review and run each tool before discussing it in interviews.

[LinkedIn](https://www.linkedin.com/in/robiul-hossen-296133412/)
