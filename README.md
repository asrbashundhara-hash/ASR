# ASR — Internal Audit Tools

Practical tools, checklists, and templates for internal audit work, built from
experience in financial audit, inventory, procurement, and compliance.

## What's inside

| Folder | Contents |
|---|---|
| `checklists/` | Ready-to-use audit checklists: inventory, procurement, financial audit, compliance |
| `templates/` | CSV templates: finding register, audit plan, inventory count sheet |
| `tools/` | Small Python utilities for audit data analysis |
| `docs/` | Notes on audit approach and methodology |
| `index.html` | Web app (GitHub Pages ready): interactive checklists with progress, in-browser duplicate payment checker, template downloads |

## Checklists

- [Inventory Audit](checklists/inventory-audit.md)
- [Procurement Audit](checklists/procurement-audit.md)
- [Financial Audit](checklists/financial-audit.md)
- [Compliance Review](checklists/compliance.md)

## Templates

- `templates/finding-register.csv` — track findings, risk rating, owner, due date, status
- `templates/audit-plan.csv` — annual/quarterly audit plan with scope and timing
- `templates/inventory-count.csv` — physical count sheet with variance columns

## Tools

- `tools/duplicate_payments.py` — flags possible duplicate payments in a CSV export
  (same vendor + amount + invoice/date proximity)
- `tools/three_way_match.py` — PO vs GRN vs invoice exception report with possible excess payment

```bash
python3 tools/duplicate_payments.py payments.csv
```

Expected columns: `vendor,invoice_no,invoice_date,amount` (extra columns are ignored).

## Roadmap

- [ ] Excel versions of the templates with formulas and conditional formatting
- [ ] Benford's law analysis tool
- [x] Three-way match (PO / GRN / invoice) exception report
- [ ] Inventory ageing and slow-moving stock analysis
- [ ] Audit report template (Word)

## Disclaimer

These are working tools and templates. Adapt them to your organisation's
policies, applicable standards (e.g. IIA Global Internal Audit Standards),
and local laws and regulations before use. Nothing here is professional advice
for a specific engagement.
