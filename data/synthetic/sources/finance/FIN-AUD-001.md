---
fixture_id: FIN-AUD-001
title: "Internal Financial Controls, Segregation of Duties and Petty Cash Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# Internal Financial Controls, Segregation of Duties and Petty Cash Policy

**Document ID:** FIN-AUD-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Corporate Controllership & Internal Audit, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Control Framework

### 1.1 Purpose
This policy establishes EKA Tech's core system of internal financial controls, enforcing strict Segregation of Duties (SoD) across accounting and treasury operations, dual-authorization thresholds for outbound bank transfers, disciplined petty cash administration, and timely monthly bank reconciliations. These preventive and detective controls safeguard corporate cash assets against fraud, unauthorized disbursements, material misstatements, and operational errors while maintaining continuous readiness for external statutory audits.

### 1.2 Scope of Application
This policy applies to all Finance, Accounting, Treasury, Procurement, Payroll, and Administrative personnel, as well as executive approvers holding banking portal tokens or ERP transaction privileges across EKA Tech headquarters and regional offices. Every employee interacting with corporate funds, vendor master records, payroll batches, or general ledger (GL) adjustments is accountable for full adherence to these control standards.

### 1.3 COSO-Aligned Control Principles
EKA Tech models its internal financial control architecture on the COSO Internal Control Framework, prioritizing four operational pillars:
1. **Preventive Authorization:** No single individual may initiate, approve, execute, and reconcile the same financial transaction from end to end.
2. **Independent Verification:** Cash balances, bank statements, and balance sheet sub-ledgers must be reconciled independently by personnel without disbursement authority.
3. **Immutable Audit Trail:** All ERP entries, vendor bank detail edits, and wire releases must generate timestamped user logs that cannot be deleted or backdated.
4. **Periodic Testing:** Internal Audit performs quarterly sample testing of wire approvals, petty cash counts, and ERP user-access entitlements.

## 2. Segregation of Duties (SoD) Matrix

### 2.1 Incompatible Financial Functions
To eliminate single-point fraud exposure, EKA Tech enforces hard system-level separation across four incompatible functional roles: **Custody of Assets** (handling cash, signing checks, releasing bank wires), **Authorization** (approving purchase orders, invoices, or payroll), **Recordkeeping** (posting GL entries and maintaining vendor/customer master data), and **Reconciliation** (matching bank statements and investigating variances).

### 2.2 Mandatory Segregation of Duties Control Table
ERP role-based access control (RBAC) profiles are provisioned strictly in accordance with the following incompatible-duty matrix:

| Financial Process Cycle | Transaction Initiator / Preparer | Independent Approver / Releaser | Recordkeeping / Master Data Custodian | Independent Reconciler |
|---|---|---|---|---|
| Accounts Payable & Vendor Setup | AP Accountant (creates invoice & payment batch) | Finance Controller / CFO (releases payment) | Procurement Ops (creates/edits Vendor Master & bank info) | GL Accountant (reconciles AP sub-ledger & bank) |
| Treasury & Outbound Wires | Treasury Analyst (drafts wire instructions) | Controller or CFO (second-tier bank token release) | GL Accounting (posts cash journal from bank feed) | Senior GL Accountant (performs monthly bank rec) |
| Accounts Receivable & Cash Receipts | AR Accountant (issues invoices & applies cash) | Credit Manager / Controller (approves credit memos) | Sales Ops / Legal (validates executed MSA terms) | GL Accountant (reconciles AR aging & bank deposits) |
| Payroll Processing | HR Operations (compiles attendance & gross pay) | CFO (final payroll batch release) | Payroll Accountant (verifies tax/social deductions) | Finance Controller (reconciles payroll GL clearing) |
| General Ledger Manual Journals | Staff Accountant (prepares journal & support) | Finance Controller (approves all manual JEs > $1,000) | System Admin (locks prior fiscal periods) | Internal Audit (reviews top-side & unusual JEs) |

Where small branch office headcount temporarily prevents full role separation, compensating controls—such as mandatory 100% transaction review by headquarters Controllership within 5 business days—must be documented in writing and approved by the CFO.

## 3. Outbound Payment and Wire Transfer Authorization Controls

### 3.1 Maker-Checker Dual Approval for Wire Transfers Above $2,000
EKA Tech maintains strict electronic banking controls across all domestic VND and international USD/EUR corporate bank accounts. Specifically, maker-checker dual approval is mandatory for all outbound bank and wire transfers exceeding $2,000 (or VND equivalent at prevailing corporate treasury rates). Under this control, the Treasury Analyst or AP Accountant ("Maker") uploads the payment instruction and supporting approved invoice packet into the corporate banking portal, while an independent authorized signatory ("Checker") verifies payee account coordinates, invoice totals, and PO approvals before releasing funds using a hardware security token or biometric multi-factor authentication.

Single-user payment initiation and release is permanently disabled at the bank portal configuration level for any transfer above $2,000. Splitting a vendor invoice or payroll disbursement into multiple sub-$2,000 transfers to bypass maker-checker review constitutes a severe control breach.

### 3.2 Tiered Outbound Wire Authorization Table
All electronic fund transfers, ACH batches, and international SWIFT wires follow the tiered approval schedule below. Convert to USD equivalent at the prevailing corporate treasury rate and apply the thresholds to the amount including cents. Above $2,000, the independent checker approves before release, followed by the second executive approver where required. At or below $2,000, the Finance Manager performs the post-release review shown in the table. Outbound wire authorization is an independent payment-release control and does not replace separate procurement or executive contract approvals required under `FIN-PRC-001`, `FIN-PRC-002`, or `MGT-GOV-001`.

| Outbound Transfer Amount (USD Equivalent) | Payment Preparer (Maker) | Mandatory First Approver (Checker) | Mandatory Second Executive Approver | Supporting Documentation Required |
|---|---|---|---|---|
| Up to $2,000 | AP / Treasury Accountant | Finance Manager (post-release daily log review) | Not required | Approved PO/Expense claim + valid VAT invoice |
| **Over $2,000 through $25,000** | **AP / Treasury Accountant** | **Finance Controller (Maker-Checker Dual Approval)** | Not required | Approved PO, 3-way match GRN, verified vendor bank details |
| Over $25,000 through $100,000 | Treasury Accountant | Finance Controller | CFO (second bank portal release) | Executed contract, Finance VP/CFO PO sign-off, callback log |
| Above $100,000 | Treasury Manager | CFO | CEO (dual executive bank release) | Board/CEO approval memo + Treasury liquidity check |

### 3.3 Vendor Bank Detail Change Verification
Before processing any change to an existing supplier's bank account number or SWIFT routing code, Procurement Operations must conduct an independent voice callback verification using a publicly listed or previously verified corporate phone number (never a phone number supplied solely inside the email requesting the bank change). Completed callback logs are attached to the Vendor Master audit ticket before the Finance Controller unlocks payment processing.

## 4. Petty Cash Administration and Imprest Fund Rules

### 4.1 Petty Cash Fund Ceiling of 15,000,000 VND
To cover urgent, low-value operational expenses where electronic bank transfer or corporate card payment is impractical (such as courier postage, minor office pantry restocking, local document notarization, or emergency building repair supplies), EKA Tech maintains a single headquarters petty cash fund operating on a strict **imprest system**. The **petty cash ceiling is strictly capped at 15,000,000 VND** at all times. Regional offices may not open independent cash boxes without written CFO authorization.

### 4.2 Disbursement Caps, Custody and Replenishment Rules
The petty cash box is maintained in a locked fire-resistant safe managed exclusively by one designated Petty Cash Custodian within Administration who holds no general ledger posting privileges or bank wire release tokens. All petty cash operations follow five binding rules:
1. **Single-Transaction Cap:** Individual cash disbursements may not exceed **1,500,000 VND** per voucher; expenses above this amount must route through standard AP bank transfer or employee expense reimbursement (`FIN-EXP-003`).
2. **Prohibited Uses:** Petty cash may never be used for employee salary advances, personal IOUs, check cashing, political donations, or splitting vendor bills exceeding 1,500,000 VND.
3. **Voucher Documentation:** Every disbursement requires a pre-numbered Petty Cash Voucher signed by both the recipient and the Custodian, accompanied by an original tax invoice or retail receipt (VAT invoice mandatory for items >= 200,000 VND).
4. **Imprest Replenishment:** When remaining physical cash drops below 4,000,000 VND—or at month-end regardless of remaining balance—the Custodian submits all numbered vouchers to AP Accounting to replenish the fund back to the exact **15,000,000 VND** ceiling via bank withdrawal or custodian transfer.
5. **Unannounced Surprise Counts:** At least once per month, an accountant independent of the Custodian performs a surprise physical cash count, confirming that `Physical Cash on Hand + Unreplenished Vouchers = 15,000,000 VND`. Any cash shortage exceeding 50,000 VND must be reported to the Finance Controller immediately.

## 5. Monthly Bank Reconciliation and Close Controls

### 5.1 Mandatory Business Day 5 Bank Reconciliation Deadline
Timely cash reconciliation is EKA Tech's primary detective control against unrecorded bank fees, duplicate wires, or unauthorized account activity. Every active corporate bank account (VND operating accounts, USD export collection accounts, tax escrow accounts, and corporate credit card clearing accounts) must undergo a **monthly bank reconciliation completed and signed off by Business Day 5** of the following calendar month.

### 5.2 Independent Reconciliation and Aged Item Resolution
The monthly bank reconciliation must be prepared by a General Ledger Accountant who has zero authority to initiate bank wires, sign checks, or handle physical petty cash, and must be formally reviewed and counter-signed by the Finance Controller by Business Day 5. Each reconciliation packet must contain the official bank-generated month-end PDF statement (downloaded directly from the banking portal), the ERP cash general ledger trial balance, an itemized list of deposits in transit and outstanding checks, and supporting explanations for any reconciling differences.

Any reconciling item remaining unresolved for more than **30 calendar days** must be escalated immediately to the CFO. Reconciling adjustments may never be written off to miscellaneous expense without documented root-cause investigation and Finance Controller sign-off.

## 6. ERP Access Governance, Exceptions and Audit Remediation

### 6.1 Quarterly User Access Reviews and Audit Trail Retention
IT Security and Corporate Controllership perform a joint quarterly User Access Review (UAR) of all ERP financial modules and online banking portals to confirm that terminated or transferred employees have had access revoked within 24 hours and that zero Segregation of Duties conflicts exist. This 24-hour quarterly UAR verification threshold is an independent audit and reconciliation control only; it never extends or replaces the operational offboarding revocation SLAs (2 hours for ordinary exits, 30 minutes for emergency exits) or contractor account expiry cutoffs. Banking portal audit logs, signed monthly bank reconciliations, petty cash count sheets, and wire approval packets are archived securely for a minimum of 10 years.

### 6.2 Reporting Control Deficiencies and Whistleblower Channel
Employees who observe policy overrides, suspicious vendor banking changes, or petty cash irregularities are obligated to report them promptly to the Finance Controller, Internal Audit, or EKA Tech's confidential Ethics & Whistleblower Hotline (`ethics@ekatech.example`). Retaliation against good-faith reporters is strictly prohibited, and confirmed control violations result in formal corrective action plans tracked to closure by Internal Audit.
