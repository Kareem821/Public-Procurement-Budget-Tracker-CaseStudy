"""
Generate 100% synthetic, anonymized procurement contract and budget grant datasets
for the Public Procurement & Budget Tracker Case Study.
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(99)

CATEGORIES = [
    "Equipment & Hardware",
    "Logistics Services",
    "Facility Maintenance",
    "Consulting & Advisory",
    "IT & Software Subscriptions",
    "Training & Operations",
]
STATUSES = [("Completed", 0.35), ("In Progress", 0.40), ("Cancelled", 0.25)]


def main():
    out_dir = Path(__file__).resolve().parent.parent / "data"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Synthetic Contracts (70 rows)
    contracts_csv = out_dir / "synthetic_contracts.csv"
    base_date = datetime(2025, 2, 1)
    with open(contracts_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "contract_id", "project_name", "scope_category", "status",
            "estimated_budget_usd", "request_date", "erp_raise_date", "po_issued_date"
        ])
        for i in range(1, 71):
            cat = random.choice(CATEGORIES)
            st = random.choices([s for s, _ in STATUSES], weights=[w_ for _, w_ in STATUSES], k=1)[0]
            budget = round(random.uniform(45000, 950000), 2)
            req_dt = base_date + timedelta(days=random.randint(0, 450))
            erp_dt = req_dt + timedelta(days=random.randint(3, 21))
            po_dt = (erp_dt + timedelta(days=random.randint(7, 45))).strftime("%Y-%m-%d") if st != "Cancelled" else ""
            w.writerow([
                f"PR-{202600 + i}",
                f"Public Operations Initiative #{i:02d}",
                cat,
                st,
                budget,
                req_dt.strftime("%Y-%m-%d"),
                erp_dt.strftime("%Y-%m-%d"),
                po_dt,
            ])

    # 2. Synthetic Program Grant Budgets (14 rows)
    grants_csv = out_dir / "synthetic_grants_budget.csv"
    with open(grants_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "program_rep", "support_type", "allocated_budget_usd",
            "actual_spent_usd", "request_status", "compliance_flag", "completion_days"
        ])
        for i in range(1, 15):
            alloc = 85000.00
            spent = round(random.uniform(2500, 28000), 2)
            st = random.choice(["Approved", "Completed", "Processing Payment", "In Review", "Pending Documents"])
            comp = "Compliant" if random.random() < 0.80 else "Non-Compliant"
            days = random.randint(12, 90)
            w.writerow([
                f"Representative-{i:02d}",
                random.choice(["Reimbursement", "Direct Transfer"]),
                alloc,
                spent,
                st,
                comp,
                days,
            ])

    print(f"Generated synthetic procurement data -> {contracts_csv} & {grants_csv}")


if __name__ == "__main__":
    main()
