# Bangladesh Labour Law — Compliance Reference

Basis: Bangladesh Labour Act 2006 (Act 42 of 2006), as amended in 2013, 2018,
by the Labour (Amendment) Ordinance 2025 and the Labour (Amendment) Act 2026
(Act 43 of 2026, in force 10 April 2026); Bangladesh Labour Rules 2015
(amended 2022). EPZ enterprises fall under the EPZ Labour Act 2019 instead.

> General compliance reference for audit purposes — not legal advice.
> Verify against the current gazetted text (bdlaws.minlaw.gov.bd) and
> sector minimum-wage gazettes before reporting findings.

## Key rules used by the Labour Law Helper

| Area | Rule | Section |
|---|---|---|
| Appointment letter + photo ID card | Mandatory before employment | s.5, Rule 19 |
| Service book | For workers other than apprentice/badli/casual | s.6 |
| Probation | 6 months clerical, 3 months others (+3 extension for skilled) | s.4(8) |
| Child labour | No employment below age 14; adolescents 14–18 restricted hours/hazardous work | ss.34–44 |
| Daily hours | 8 normal, max 10 with overtime | s.100 |
| Rest interval | 1 hour after 6 hours, or ½ hour after 5 hours | s.101 |
| Weekly hours | 48 normal, max 60 with overtime, yearly average ≤ 56 | s.102 |
| Weekly holiday | 1 day (factories/industrial), 1.5 days (shops/offices) | s.103 |
| Overtime rate | 2× ordinary rate of basic + DA; hourly = monthly basic ÷ 208 | s.108, Rule 102 |
| Casual leave | 10 days/year, full pay | s.115 |
| Sick leave | 14 days/year, full pay, medical certificate | s.116 |
| Annual leave | 1 day per 18 days worked (offices/shops), 1 per 14 (factories, since 2025/26) | s.117 |
| Festival holidays | 13 days/year (was 11 before 2026 amendment) | s.118 |
| Maternity benefit | 120 days (60 before + 60 after), 6 months' service, max 2 surviving children | ss.46–48 |
| Wage payment | By 7th working day after wage period | s.123 |
| Festival bonus | 2 per year, each up to 1 month's basic, after 1 year's service | Rule 111(5) |
| Termination (no misconduct) | 120 days' notice (monthly-rated permanent), 60 days others; 30 days' wages per completed year or gratuity if higher | s.26 |
| Resignation | 60 days' notice (monthly-rated permanent); benefit 7/15/30 days' wages per year by service (≤3 / 3–10 / 10+ years) | s.27 |
| Retirement | Age 60 | s.28 |
| Provident fund | Mandatory for establishments with 100+ permanent workers (2025/26 amendment) | Ch. XVII |
| Gratuity | 30 days' wages per year; 45 days after 10 years (definition) | s.2(10) |
| Minimum wage | Sector gazettes, e.g. garments Tk 12,500 (Dec 2023); wage board review every 3 years | s.139 |
| Safety committee | Mandatory at 50+ workers | s.90A |
| Group insurance | 100+ permanent workers | s.99 |
| WPPF | 5% of net profit for covered companies | Ch. XV |

## Audit approach

1. Take the employee master / payroll export.
2. Run it through the Labour Law Helper (web) or `tools/labour_compliance.py`.
3. For each flagged issue, vouch to source documents (appointment letter,
   attendance, payroll, leave register) before raising a finding.
4. Rate findings: child labour / unpaid wages / no appointment letter = High;
   hours/overtime/leave shortfalls = Medium; documentation gaps = Low.
