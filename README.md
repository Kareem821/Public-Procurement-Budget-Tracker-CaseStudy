# Public Procurement & Budget Governance Tracker (Anonymized Case Study)

> **Confidentiality Notice:** All figures, entity names, and records in `data/` are **100% synthetic** and created strictly to demonstrate KPI modeling, ERP/PO stage tracking, and Excel/VBA workflow design.

---

## Dashboard Previews

### Procurement Requests (PRs) Tracker & SLA
![PRs Tracker Overview](screenshots/prs_tracker_overview.png)
![PRs Tracker SLA](screenshots/prs_tracker_sla.png)

### Grant Budget & Risk Assessment
![Budget Overview](screenshots/emf_budget_overview.png)
![Risk Assessment](screenshots/emf_risk_assessment.png)

## Business Problem
Procurement and grant-administration teams managing dozens of parallel contracts often lack a unified view connecting initial request intake, ERP submission, purchase-order (PO) issuance, and actual budget burn rate.

## Dashboard & Tracker Architecture
1. **Procurement Requests (PRs) Tracker (`data/synthetic_contracts.csv`):**
   - Monitors contract lifecycle across statuses (`Completed`, `In Progress`, `Cancelled`)
   - Measures cycle-time SLA between `request_date`, `erp_raise_date`, and `po_issued_date`
   - Ranks Top Scope Categories by contract count and budget allocation
2. **Program Budget & Compliance Tracker (`data/synthetic_grants_budget.csv`):**
   - Tracks `Allocated Budget` vs. `Actual Spent` vs. `Remaining Budget`
   - Flags `Compliant` vs. `Non-Compliant` documentation and monitors completion turnaround (days)
3. **VBA Workflow Automation Pattern:**
   - Automated data-entry validation, dynamic report refresh, and timestamped status logging for high-volume operational sheets.

---

## Reproducing the Synthetic Dataset
```bash
python scripts/generate_procurement_data.py
```
