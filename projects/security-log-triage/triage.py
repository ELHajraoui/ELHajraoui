"""Review repeated failed sign-ins in an exported, normalized CSV."""
import argparse
import csv
from collections import Counter
from pathlib import Path

REQUIRED = {"event_id", "username", "source_ip"}


def summarize(path, threshold=3):
    if threshold < 1:
        raise ValueError("Threshold must be at least 1.")
    counts = Counter()
    with Path(path).open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires event_id, username and source_ip columns.")
        for row in reader:
            if (row.get("event_id") or "").strip() != "4625":
                continue
            user = (row.get("username") or "").strip().casefold()
            source = (row.get("source_ip") or "").strip() or "(unknown)"
            if user:
                counts[(user, source)] += 1
    return [
        (user, source, count)
        for (user, source), count in sorted(
            counts.items(), key=lambda item: (-item[1], *item[0])
        )
        if count >= threshold
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Normalized Windows logon event CSV")
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    try:
        candidates = summarize(args.csv_file, args.threshold)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    print("Account | Source | Failed sign-ins")
    for user, source, count in candidates:
        print(f"{user} | {source} | {count}")
    if not candidates:
        print("No groups reached the review threshold.")
    print("Review candidates only; a count alone does not establish an attack.")


if __name__ == "__main__":
    main()
