"""Summarize simulated authentication events from a CSV file."""
import argparse
import csv
from collections import Counter

def analyze(rows, threshold=3):
    if threshold < 1:
        raise ValueError("Threshold must be positive.")
    failures = Counter()
    total = 0
    ignored = 0
    for row in rows:
        event, account = row.get("event", "").strip().lower(), row.get("account", "").strip()
        if event not in ("success", "failure") or not account:
            ignored += 1
            continue
        total += 1
        if event == "failure":
            failures[account] += 1
    return total, ignored, [(account, count) for account, count in failures.most_common()
                            if count >= threshold]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--threshold", type=int, default=3)
    args = p.parse_args()
    try:
        with open(args.file, newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            if not {"event", "account"}.issubset(reader.fieldnames or []):
                raise ValueError("CSV must have event and account columns.")
            total, ignored, alerts = analyze(reader, args.threshold)
    except (OSError, ValueError) as error:
        p.error(str(error))
    print(f"Valid events: {total} | Ignored rows: {ignored}")
    for account, count in alerts:
        print(f"REVIEW: {account} — {count} failed logins")
    if not alerts:
        print("No accounts reached the review threshold.")

if __name__ == "__main__":
    main()
