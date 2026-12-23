#!/usr/bin/env python3
"""Bangladesh Labour Act compliance checker (bulk, CSV).

Usage:
    python3 labour_compliance.py employees.csv

Columns (see templates/labour-compliance.csv):
    employee_id,name,age,appointment_letter,id_card,service_book,
    probation_months,clerical,daily_hours,weekly_hours,weekly_holiday_days,
    overtime_rate,wage_pay_day,casual_leave,sick_leave,festival_holidays,
    annual_leave_per_days,maternity_days,festival_bonus_per_year,
    termination_notice_days,retirement_age

Basis: Labour Act 2006 as amended to 2026. Audit reference only,
not legal advice -- vouch flags to source documents before reporting.
"""

import csv
import sys

YES = {"yes", "y", "true", "1"}


def check(row):
    issues = []  # (severity, message, section)

    def num(key, default=None):
        try:
            return float(row.get(key, ""))
        except (TypeError, ValueError):
            return default

    def yes(key):
        return str(row.get(key, "")).strip().lower() in YES

    age = num("age")
    if age is not None and age < 14:
        issues.append(("HIGH", f"Age {age:g} — child labour prohibited", "ss.34-44"))
    elif age is not None and age < 18:
        issues.append(("MEDIUM", f"Age {age:g} — adolescent: restricted hours, "
                                 "no hazardous work, fitness certificate", "ss.34-44"))
    if not yes("appointment_letter"):
        issues.append(("HIGH", "No appointment letter", "s.5"))
    if not yes("id_card"):
        issues.append(("MEDIUM", "No photo identity card", "s.5"))
    if not yes("service_book"):
        issues.append(("LOW", "No service book", "s.6"))

    probation = num("probation_months")
    limit = 6 if yes("clerical") else 3
    if probation is not None and probation > limit + (0 if yes("clerical") else 3):
        issues.append(("MEDIUM", f"Probation {probation:g} months exceeds limit "
                                 f"({limit} months"
                                 f"{'' if yes('clerical') else ' +3 skilled extension'})",
                       "s.4(8)"))

    daily, weekly = num("daily_hours"), num("weekly_hours")
    if daily is not None and daily > 10:
        issues.append(("HIGH", f"Daily hours {daily:g} exceed max 10 with overtime", "s.100"))
    elif daily is not None and daily > 8 and (num("overtime_rate") or 0) < 2:
        issues.append(("MEDIUM", "Overtime worked but rate below 2x", "s.108"))
    if weekly is not None and weekly > 60:
        issues.append(("HIGH", f"Weekly hours {weekly:g} exceed max 60 with overtime", "s.102"))
    holiday = num("weekly_holiday_days")
    if holiday is not None and holiday < 1:
        issues.append(("HIGH", f"Weekly holiday {holiday:g} day(s), minimum 1", "s.103"))

    pay_day = num("wage_pay_day")
    if pay_day is not None and pay_day > 7:
        issues.append(("MEDIUM", f"Wages paid on day {pay_day:g}, after 7th working day", "s.123"))

    for key, minimum, label, sec in [
        ("casual_leave", 10, "Casual leave", "s.115"),
        ("sick_leave", 14, "Sick leave", "s.116"),
        ("festival_holidays", 13, "Festival holidays", "s.118"),
        ("maternity_days", 120, "Maternity benefit days", "s.46"),
        ("festival_bonus_per_year", 2, "Festival bonuses per year", "Rule 111(5)"),
        ("termination_notice_days", 120, "Termination notice (monthly-rated permanent)", "s.26"),
    ]:
        val = num(key)
        if val is not None and val < minimum:
            issues.append(("MEDIUM", f"{label} {val:g}, minimum {minimum}", sec))

    per = num("annual_leave_per_days")
    if per is not None and per > 18:
        issues.append(("MEDIUM", f"Annual leave 1 per {per:g} days worked; "
                                 "minimum 1 per 18 (1 per 14 in factories)", "s.117"))

    retire = num("retirement_age")
    if retire is not None and retire < 60:
        issues.append(("LOW", f"Retirement age {retire:g}, Act provides 60", "s.28"))
    return issues


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    total = 0
    for row in rows:
        issues = check(row)
        if issues:
            total += len(issues)
            print(f"\n{row.get('employee_id','?')} {row.get('name','')}: "
                  f"{len(issues)} issue(s)")
            for sev, msg, sec in issues:
                print(f"  [{sev}] {msg} ({sec})")
    print(f"\n{total} issue(s) across {len(rows)} employee(s). "
          "Vouch to source documents before reporting.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
