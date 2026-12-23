#!/usr/bin/env python3
"""Flag possible duplicate payments in a CSV export.

Usage:
    python3 duplicate_payments.py payments.csv

Expected columns (extra columns are ignored):
    vendor, invoice_no, invoice_date, amount

A group is flagged when the same vendor has the same amount and either
the same invoice number or invoice dates within 7 days of each other.
Review flagged groups manually -- legitimate recurring payments
(e.g. monthly rent) will also appear.
"""

import csv
import sys
from collections import defaultdict
from datetime import datetime


def parse_date(value):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value.strip(), fmt).date()
        except (ValueError, AttributeError):
            continue
    return None


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    required = {"vendor", "invoice_no", "invoice_date", "amount"}
    if not rows or not required.issubset(rows[0].keys()):
        print(f"CSV must contain columns: {', '.join(sorted(required))}")
        return 1

    groups = defaultdict(list)
    for i, row in enumerate(rows, start=2):  # row 1 is the header
        key = (row["vendor"].strip().lower(), row["amount"].strip())
        groups[key].append((i, row))

    flagged = 0
    for (vendor, amount), items in sorted(groups.items()):
        if len(items) < 2:
            continue
        invoices = [r["invoice_no"].strip().lower() for _, r in items]
        dates = [parse_date(r["invoice_date"]) for _, r in items]
        same_invoice = len(set(invoices)) < len(invoices)
        close_dates = any(
            a and b and abs((a - b).days) <= 7
            for idx, a in enumerate(dates)
            for b in dates[idx + 1:]
        )
        if same_invoice or close_dates:
            flagged += 1
            print(f"\nPossible duplicates: vendor={vendor!r} amount={amount}")
            for line, row in items:
                print(
                    f"  line {line}: invoice={row['invoice_no']} "
                    f"date={row['invoice_date']}"
                )

    print(f"\n{flagged} possible duplicate group(s) in {len(rows)} rows.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
