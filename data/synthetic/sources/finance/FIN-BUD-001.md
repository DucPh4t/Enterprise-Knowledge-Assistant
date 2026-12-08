---
fixture_id: FIN-BUD-001
title: "Departmental Budget Planning and Variance Control Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Departmental Budget Planning and Variance Control Policy

**Document ID:** FIN-BUD-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Financial Planning & Analysis (FP&A), EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Budget Governance

### 1.1 Policy Objective
This policy defines EKA Tech's structured methodology for annual operating and capital budget formulation, rolling quarterly forecast refreshes, monthly actual-versus-budget variance monitoring, and mid-year budget reallocations. Disciplined financial planning aligns departmental spending with strategic revenue targets, protects operating margins and cash runway, and enforces transparent executive accountability across every corporate cost center.

### 1.2 Scope and Fiscal Calendar
This policy governs all organizational departments, engineering squads, commercial units, and corporate support functions operating within EKA Tech. EKA Tech observes a calendar fiscal year running from **January 1 through December 31**, subdivided into four fiscal quarters (Q1: Jan–Mar, Q2: Apr–Jun, Q3: Jul–Sep, Q4: Oct–Dec). All budgets are maintained in both local functional currency (VND) and consolidated reporting currency (USD) using fixed annual planning exchange rates published by FP&A prior to budget kickoff.

### 1.3 Roles and Cost Center Ownership
Each operational department is assigned a unique four-digit Cost Center Code and a designated **Budget Owner** (typically a Department Head or VP). Budget Owners bear direct responsibility for preparing realistic bottom-up spend estimates, authorizing requisitions within their approved envelope, participating in quarterly re-forecasting, and explaining material deviations from plan. The FP&A team acts as central coordinator, challenging assumptions, consolidating company-wide profit-and-loss (P&L) models, and advising the Chief Financial Officer (CFO) and Executive Committee.

## 2. Annual Budget Planning Cycle and November 15 Lock

### 2.1 Zero-Based and Driver-Based Budgeting Methodology
EKA Tech employs a hybrid driver-based and zero-based budgeting approach. Core recurring spend—such as headcount salaries, payroll taxes, cloud production infrastructure, and enterprise software licenses—is modeled from operational drivers (approved hiring plans, customer volume growth, and contracted license seats). Discretionary non-headcount categories—including marketing campaigns, external consulting, travel and entertainment (T&E), and team events—are justified from zero each year rather than automatically rolled forward from prior-year spend.

### 2.2 Annual Planning Calendar and Mandatory Lock Date
To ensure executive leadership and the Board of Directors have finalized operating allocations well ahead of the new fiscal year, EKA Tech enforces a strict annual budgeting schedule culminating in an **annual budget lock on November 15** each calendar year:

| Planning Milestone | Target Date | Responsible Parties | Required Deliverable |
|---|---|---|---|
| Strategic Targets & Planning Assumptions Release | September 15 | CEO, CFO, FP&A | Top-down revenue targets, hiring envelopes, FX planning rate |
| Departmental Bottom-Up Budget Submissions | October 15 | All Budget Owners | Cost center OpEx, CapEx, and Headcount templates in FP&A portal |
| FP&A Challenge & Cross-Department Consolidation | October 16 – October 31 | FP&A + Department VPs | Consolidated P&L draft, headcount reconciliation, gap analysis |
| Executive Committee Budget Review & Trade-Offs | November 1 – November 10 | CEO, CFO, Executive Team | Final adjustments to departmental envelopes and strategic reserves |
| **Annual Budget Lock** | **November 15** | **CFO & FP&A** | **Frozen baseline annual budget uploaded to ERP; no further baseline edits** |
| Board of Directors Formal Ratification | First week of December | CFO, CEO, Board | Ratified FY operating plan and authorized Q1 hiring requisitions |

Once the annual budget lock occurs on **November 15**, baseline budget figures in the ERP system are permanently frozen as the official "Original Plan" benchmark for the entire upcoming fiscal year. Subsequent changes in business outlook are captured exclusively through the quarterly forecast refresh mechanism rather than rewriting the locked November 15 baseline.

### 2.3 Budget Categories and Cost Classification
Departmental submissions must separate spending cleanly into four distinct control pools:
1. **Personnel & Compensation (Headcount Pool):** Base salaries (aligned with synthetic corporate bands), statutory payroll contributions, variable KPI bonus accruals, and recruiting fees. Unspent headcount dollars resulting from delayed hiring may not be repurposed into discretionary vendor spend without CFO authorization.
2. **Operating Expenses (OpEx Pool):** Cloud hosting, SaaS subscriptions, marketing programs, professional services, travel and hospitality, office rent, and training.
3. **Capital Expenditures (CapEx Pool):** Capitalized laptops, server equipment, office build-outs, and furniture meeting the $1,000 unit capitalization threshold and >12-month useful life requirement in `FIN-PRC-002` (Leasehold Improvements are governed by their separate $2,500 per-project threshold in `FIN-PRC-002`).
4. **Corporate Contingency Reserve:** A central buffer (3% to 5% of total OpEx) managed exclusively by the CFO to absorb unforeseen regulatory, macroeconomic, or emergency security costs.

## 3. Quarterly Forecast Refresh Protocol

### 3.1 Rolling Quarterly Re-Forecasting Cadence
Because technology markets and hiring velocity evolve throughout the year, EKA Tech conducts a mandatory **quarterly forecast refresh** at the beginning of every fiscal quarter (Q1 refresh in April covering Q2–Q4, Q2 refresh in July covering Q3–Q4, and Q3 refresh in October covering Q4). Actual closed results from completed months are locked into the model, while remaining quarters of the fiscal year are updated with refreshed revenue projections, revised start dates for open headcount requisitions, and updated cloud consumption trajectories.

### 3.2 Forecast Submission and Sign-Off Deadlines
By **Business Day 6** following quarter close, Accounting publishes final departmental actuals. Budget Owners must update their remaining-year forecast templates in the FP&A planning workspace by **Business Day 10**, documenting key operational drivers behind any revision exceeding 5% of prior forecast. FP&A consolidates the updated full-year outlook and presents the Quarterly Forecast Package to the CFO and Executive Committee by Business Day 15. Importantly, a quarterly forecast refresh updates cash-flow visibility and executive projections, but does not automatically grant incremental spending authority above the locked November 15 annual budget without formal supplemental approval.

## 4. Monthly Variance Monitoring and CFO Escalation Controls

### 4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
Within 7 business days after each month-end close, FP&A distributes the Departmental Budget-vs-Actuals Scorecard to all Budget Owners and executive leadership. Strict variance accountability applies to both monthly and quarterly actual results compared against the locked annual budget and latest quarterly forecast.

Specifically, any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 (triggered whenever either the percentage or absolute dollar threshold is breached) requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication. Unfavorable variances are classified into a single tier in strict descending precedence (Tier 4 → Tier 3 → Tier 2 → Tier 1; Tier 3 applies when not already Tier 4). When a budget denominator is zero, do not compute or assign 0% percentage variance: mark percentage variance as `N/A`, apply the determinable absolute dollar thresholds (and cumulative YTD percentage condition when YTD percentage is validly defined) in the same Tier 4 → Tier 1 precedence, and classify absolute unfavorable variance `<= $2,500` as Tier 1 if no higher tier is triggered. Variance tier classification never grants spending authority outside approved budgets; supplemental funding rules apply independently. The escalation framework for unfavorable variances is detailed below:

| Variance Severity Tier | Monthly / Quarterly Unfavorable Variance Trigger (Highest-Precedence Match) | Required Explanation & Documentation | Review & Approval Authority |
|---|---|---|---|
| Tier 1 — Within Tolerance | Not Tier 4/3/2, and `<= 5%` and `<= $2,500` | No written memo required; routine FP&A tracking | Budget Owner |
| Tier 2 — Advisory Watch | Not Tier 4/3, and (`> 5%` or `> $2,500`) | Brief 2–3 line commentary inside FP&A variance portal | FP&A Manager + Department Head |
| Tier 3 — Material Variance (CFO Escalation) | Not Tier 4, and (**`> 10%` or `> $5,000`**) | **Formal written CFO narrative explanation (Root Cause + Recovery Plan)** | **CFO + Department VP** |
| Tier 4 — Critical Overrun | `> 20%` or `> $25,000` or cumulative YTD unfavorable variance `> 10%` | Mandatory CFO narrative + immediate freeze on discretionary POs | CFO + CEO |

### 4.2 Required Content of a CFO Narrative Explanation
A compliant CFO narrative explanation memo must address four explicit elements:
1. **Timing vs. Permanent Classification:** Clearly distinguish whether the overrun represents a timing shift (e.g., an annual invoice billed in March instead of April that will self-correct next quarter) or a permanent structural cost increase.
2. **Root Cause Attribution:** Identify specific drivers such as unplanned cloud compute spikes, vendor price hikes, unbudgeted contractor backfill, or misclassified GL journal entries.
3. **Mitigation and Offset Plan:** Detail concrete offsetting savings within the same cost center over the remaining quarters to return full-year spend to budget.
4. **Forward Forecast Impact:** Confirm whether the variance alters the full-year outlook in the upcoming quarterly forecast refresh.

Favorable variances (underspending) exceeding 15% or $15,000 also require a brief FP&A note to verify that planned strategic initiatives are not stalled and that all incurred vendor liabilities have been properly accrued.

## 5. Budget Reallocations, Supplemental Requests and Year-End Rules

### 5.1 Intra-Departmental Reallocations and Supplemental Funding
Budget Owners may reallocate up to $10,000 per quarter across non-headcount OpEx sub-accounts within their own cost center (for example, shifting funds from conference travel to digital marketing) upon FP&A logging. Transfers between separate departments, conversions between CapEx and OpEx pools, or use of unspent headcount savings for vendor spend require explicit CFO approval. Requests for new incremental funding outside the locked November 15 budget require a formal Supplemental Budget Request demonstrating incremental ROI or regulatory necessity, approved by the CFO (up to $50,000) or CEO and Board Chair (above $50,000).

### 5.2 Prohibition of Year-End "Use-It-or-Lose-It" Spending
Unspent departmental budget balances expire cleanly at 11:59 PM on December 31 and do not automatically roll over into the following fiscal year. EKA Tech strictly prohibits accelerated fourth-quarter "use-it-or-lose-it" spending, unnecessary prepayments, or artificial purchase orders designed solely to exhaust remaining allocations. Procurement and FP&A review all discretionary requisitions submitted after November 15 to verify genuine current-year operational delivery and adherence to accrual accounting rules.
