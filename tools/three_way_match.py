#!/usr/bin/env python3
"""Three-way match checker: PO vs GRN vs invoice.

Usage:
    python3 three_way_match.py purchases.csv

Expected columns (extra columns are ignored):
    po_no, item, po_qty, po_rate, grn_qty, invoice_qty, invoice_rate

Flags quantity mismatches and rate variances, and estimates the
possible excess payment on exception lines.
"""

import csv
import sys


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    required = {"po_no", "item", "po_qty", "po_rate",
                "grn_qty", "invoice_qty", "invoice_rate"}
    if not rows or not required.issubset(rows[0].keys()):
        print(f"CSV must contain columns: {', '.join(sorted(required))}")
        return 1

    exceptions = ok = 0
    for i, row in enumerate(rows, start=2):
        po_qty, grn_qty, inv_qty = (float(row["po_qty"]), float(row["grn_qty"]),
                                    float(row["invoice_qty"]))
        po_rate, inv_rate = float(row["po_rate"]), float(row["invoice_rate"])
        issues = []
        if inv_qty > grn_qty:
            issues.append(f"invoice qty {inv_qty:g} exceeds GRN qty {grn_qty:g} "
                          "(paying for goods not received)")
        if grn_qty != po_qty:
            issues.append(f"GRN qty {grn_qty:g} differs from PO qty {po_qty:g}")
        if inv_rate != po_rate:
            pct = (inv_rate - po_rate) / po_rate * 100 if po_rate else 0
            issues.append(f"invoice rate {inv_rate:g} differs from PO rate "
                          f"{po_rate:g} ({pct:.2f}%)")
        excess = (max(0, inv_qty - grn_qty) * inv_rate
                  + max(0, inv_qty * (inv_rate - po_rate)))
        if issues:
            exceptions += 1
            print(f"\nEXCEPTION line {i}: {row['po_no']} / {row['item']}")
            for issue in issues:
                print(f"  - {issue}")
            if excess > 0:
                print(f"  - Possible excess payment: {excess:,.2f}")
        else:
            ok += 1

    print(f"\n{exceptions} exception line(s), {ok} matched line(s), "
          f"{len(rows)} total.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
