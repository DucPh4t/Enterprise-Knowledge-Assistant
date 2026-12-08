# G6 · Toàn văn cuối cùng, Metadata & SHA-256 (Đã áp dụng G6.1–G6.6)

> `review_log.jsonl` vẫn 0 entries (chờ Human Review chính thức cuối cùng).

| ID | Effective Date | ACL | Words | content_sha256 |
|---|---|---|---:|---|
| `FIN-PRC-001` | `2026-01-01` | `finance` | 1522 | `8d3eee976a6826427506cc35636575ea3ccba80cf7790b7d65acc9b3a1d07798` |
| `FIN-PRC-002` | `2026-01-01` | `finance` | 1734 | `3cc6da6a72fb279a839fdac6b45ac983fe0d8558ffef9e78a8e9a65a65d152b5` |
| `FIN-AUD-001` | `2026-01-01` | `finance` | 1773 | `84a262bd8efc2404e056fa555a50ba84fe13b0c69d23d9e0921b40a6bcbbf039` |
| `MGT-GOV-001_v2` | `2026-01-01` | `management` | 1514 | `a56ca6a12eb3d72a0c5bf666e27954d4b2e943d9d1a2c674d5b5b07572e8db3d` |

---

## FIN-PRC-001

```markdown
---
fixture_id: FIN-PRC-001
title: "Software, Cloud and SaaS Procurement Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Software, Cloud and SaaS Procurement Policy

**Document ID:** FIN-PRC-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Finance & Procurement Operations, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Governance Principles

### 1.1 Purpose
This policy establishes standardized controls, financial approval thresholds, security vetting requirements, and contract governance for purchasing commercial software licenses, cloud infrastructure services, API subscriptions, and Software-as-a-Service (SaaS) applications across EKA Tech. Consistent enforcement protects company budgets against uncontrolled subscription sprawl, ensures vendor compliance with enterprise security standards, and creates an auditable record for external financial reviews.

### 1.2 Scope of Application
This policy applies to all full-time employees, contractors, department heads, and executive officers initiating, renewing, expanding, or modifying any software, cloud platform, or digital subscription commitment on behalf of EKA Tech. Covered spend includes perpetual software licenses, annual or monthly SaaS subscriptions, cloud compute and storage commitments (AWS, GCP, Azure, or specialized AI API providers), developer productivity tools, and enterprise data feeds. Procurement of physical computing equipment, workstations, monitors, networking gear, and office furniture is explicitly excluded from this document and is governed separately under the Hardware and Office Asset Procurement Policy (`FIN-PRC-002`).

### 1.3 Core Procurement Principles
Every software and cloud acquisition must satisfy four foundational principles before a Purchase Order (PO) is issued or a contract is executed:
1. **Verified Business Need:** Requisitioners must confirm that no existing EKA Tech enterprise tool already provides equivalent functionality.
2. **Budget Alignment:** Spend must map to an approved departmental cost center and existing OpEx budget line.
3. **Competitive Fairness:** Vendor selection must be free of undisclosed conflicts of interest and supported by competitive market comparisons at required spend tiers.
4. **Security & Legal Clearance:** Any tool storing, processing, or transmitting corporate or customer data must pass formal Information Security and Legal review prior to production access.

## 2. Spend Tiers, Quotes and Approval Authority Matrix

### 2.1 Annualized Contract Value Calculation
For threshold determination under this policy, contract value is measured on an **Annualized Contract Value (ACV)** basis or total committed contract value for multi-year agreements, whichever is greater. Monthly recurring subscriptions are multiplied by twelve (12) to evaluate annual approval thresholds, while monthly billing rates are independently assessed against the Information Security review trigger. Splitting a single software purchase into multiple smaller requisitions, separate departmental workspaces, or staggered monthly invoices to evade review thresholds is strictly prohibited.

### 2.2 Approval Matrix and Competitive Bidding Table
Select one matrix row based on the contract value determined in Section 2.1, including fractional dollars. Apply the independent thresholds in Section 2.3 in addition to that row. Above $100,000, the scored RFP still requires at least three quotes unless a documented sole-source waiver under Section 5 is approved, and Finance VP sign-off precedes joint CFO and CEO approval.

| Annualized Spend Tier (USD) | Competitive Quote Requirement | Required Operational & Security Reviews | Final Financial Approval Authority | Contracting Instrument |
|---|---|---|---|---|
| Up to $6,000 / year | Single vendor pricing sheet | Department Manager + IT Catalog check | Department Manager | Standard online terms or PO |
| Over $6,000 through $10,000 / year | Minimum 2 written vendor quotes recommended | Mandatory InfoSec Review + IT Architecture check | Department Manager + Finance Controller | Purchase Order + DPA |
| Over $10,000 through $25,000 / year | Minimum 3 competitive vendor quotes required | Mandatory InfoSec Review + Legal MSA/DPA review | Department VP + Finance Controller | Countersigned MSA + PO |
| Over $25,000 through $100,000 / year | Minimum 3 competitive vendor quotes (Formal RFP) | Mandatory InfoSec Audit + Legal Counsel review | Finance VP sign-off + Department VP | Countersigned MSA + Formal PO |
| Above $100,000 / year | Formal RFP with scored vendor matrix | InfoSec Audit + External Legal if required | CFO + CEO dual executive approval | Board-notified MSA + PO |

### 2.3 Mandatory Threshold Rules
Three non-negotiable governance thresholds apply across all departments:
- **Information Security Review Threshold:** Any SaaS application, cloud service, or third-party API subscription costing more than $500/month requires a completed Information Security and Data Privacy review before contract signature or corporate credit card enrollment. Subscriptions that ingest corporate or confidential customer data or integrate with single sign-on (SSO) identity directories also trigger mandatory security review regardless of price, including at or below $500/month.
- **Three-Quote Competitive Bidding Threshold:** Any software, cloud, or SaaS commitment exceeding $10,000/year requires at least 3 written competitive vendor quotes comparing functionality, licensing tiers, total cost of ownership, and implementation fees.
- **Finance VP Sign-Off Threshold:** Any software, cloud, or SaaS contract exceeding $25,000/year requires explicit Finance VP sign-off in the procurement portal prior to vendor execution. Contracts signed without Finance VP authorization are considered unauthorized commitments and may result in personal accountability review.

## 3. Requisition, Security Vetting and Vendor Onboarding Workflow

### 3.1 Step-by-Step Procurement Process
All software acquisitions follow a standardized five-stage lifecycle within the EKA Procurement Portal:
1. **Software Intake Request:** The requester submits business justification, user seat forecast, data classification profile, cost center code, and vendor quotes (where required).
2. **IT Consolidation Check:** IT Operations verifies within 2 business days whether unused licenses already exist in the enterprise pool or whether an approved incumbent tool satisfies the requirement.
3. **Security and Privacy Vetting:** For any SaaS exceeding $500/month, or handling corporate/confidential/restricted data, or integrating with SSO regardless of price (including at or below $500/month), the Security team evaluates SOC 2 Type II or ISO 27001 attestations, encryption standards, data residency, and sub-processor lists within 5 business days.
4. **Legal and Commercial Negotiation:** Legal reviews Master Services Agreements (MSAs), Data Processing Agreements (DPAs), liability caps, and service-level agreements (SLAs). Procurement negotiates multi-seat volume discounts and removes unfavorable auto-renewal traps.
5. **Purchase Order Issuance and Provisioning:** Following final financial sign-off, Finance issues a numbered Purchase Order. Invoices referencing an unapproved or missing PO will be placed on payment hold by Accounts Payable.

### 3.2 Vendor Onboarding and Conflict of Interest Disclosure
New software vendors must complete EKA Tech's Vendor Onboarding Packet prior to first payment, supplying tax registration certificates (W-9/W-8BEN-E or local corporate tax registration), verified banking coordinates confirmed via callback validation, and anti-bribery compliance certification. Any employee holding an equity stake above 1%, advisory role, or immediate family relationship with a proposed vendor must file a written Conflict of Interest disclosure with Finance and recuse themselves from vendor scoring and approval.

## 4. Subscription Lifecycle, Renewals and Cloud FinOps Controls

### 4.1 Renewal Management and 60-Day Opt-Out Rule
Procurement maintains a centralized SaaS Contract Registry tracking renewal dates, seat counts, and notice windows. Contract owners receive automated alerts 90 days and 60 days prior to contract expiration. All annual SaaS agreements must be reviewed at least 60 calendar days before renewal to reclaim inactive seats (defined as accounts with zero login activity over 45 consecutive days) or issue formal non-renewal notices. Auto-renewal clauses exceeding a 5% annual price uplift are prohibited without Finance Controller exception approval.

### 4.2 Cloud Infrastructure Spend Governance
Cloud platform accounts (AWS, GCP, Azure, and managed AI inference services) must be provisioned exclusively under EKA Tech's centralized enterprise billing organization. Engineering and Data teams must tag all cloud resources with `cost_center`, `environment`, and `owner` metadata. Budget alerts trigger automatically at 75%, 90%, and 100% of monthly departmental allocations. Reserved Instance or Savings Plan commitments exceeding $25,000/year follow the Finance VP sign-off requirement outlined in Section 2.2.

### 4.3 Prohibition of Shadow IT and Personal Credit Card Purchases
Employees are strictly prohibited from purchasing recurring SaaS tools on personal credit cards for subsequent expense reimbursement when annual spend exceeds $1,200/year or when the tool accesses corporate data repositories. Corporate procurement cards (P-Cards) may be used for low-risk developer utilities under $500/month only after IT catalog registration. Unapproved SaaS subscriptions discovered during quarterly expense audits will be terminated and costs charged back to the responsible manager's discretionary budget.

## 5. Sole-Source Exceptions, Audit Trail and Compliance

### 5.1 Sole-Source Waiver Criteria
When fewer than three competitive vendor quotes are obtainable for contracts above $10,000/year, the requester must submit a Sole-Source Justification Form proving one of the following criteria: proprietary compatibility with EKA Tech's core production architecture, exclusive intellectual property rights held by a single provider, or emergency security remediation required within 48 hours. Sole-source waivers over $10,000 through $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off. An approved sole-source waiver waives only the competitive quote count requirement and does not waive mandatory Information Security review, Legal review, Finance VP sign-off above $25,000, or CFO and CEO approval above $100,000.

### 5.2 Recordkeeping and Non-Compliance
All requisition packets, competitive quote comparisons, security sign-off certificates, executed MSAs, and Purchase Orders are archived digitally in the Finance ERP repository for a minimum of 7 years (or 10 years where required by statutory Vietnamese tax retention law). Repeated breaches of this policy—including unauthorized contract execution, quote splitting, or bypassing mandatory InfoSec review—are escalated to the Finance VP and Internal Audit for formal corrective action under EKA Tech's Code of Business Conduct.

```

---

## FIN-PRC-002

```markdown
---
fixture_id: FIN-PRC-002
title: "Hardware and Office Asset Procurement Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Hardware and Office Asset Procurement Policy

**Document ID:** FIN-PRC-002  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Finance & Procurement Operations, EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Governance Principles

### 1.1 Purpose
This policy establishes standardized financial controls, approval thresholds, receiving verification protocols, fixed-asset capitalization standards, and depreciation schedules for purchasing physical IT hardware and office assets across EKA Tech. Consistent enforcement safeguards company capital expenditure (CapEx) budgets, prevents unauthorized physical inventory loss, maintains accurate fixed-asset registers, and ensures full compliance with external audit and tax accounting standards.

### 1.2 Scope of Application
This policy applies to all full-time employees, IT administrators, facilities managers, department heads, and executives requesting, receiving, transferring, or disposing of tangible hardware and office equipment on behalf of EKA Tech. Covered categories include laptops, desktop workstations, servers, networking switches, monitors, mobile test devices, conference room audio-visual systems, ergonomic desks, seating, office appliances, and security hardware. Procurement of software licenses, cloud infrastructure subscriptions, and SaaS applications is explicitly excluded from this policy and is governed separately under the Software, Cloud and SaaS Procurement Policy (`FIN-PRC-001`).

### 1.3 Core Procurement Principles
Every hardware and office asset purchase must satisfy four foundational principles before a Purchase Order (PO) is released to a supplier:
1. **Standardized Specification:** IT equipment must conform to EKA Tech's approved Hardware Catalog to guarantee warranty support, endpoint security compatibility, and spare-part availability.
2. **Budget Alignment:** Requisitions must reference an approved CapEx or Office OpEx budget line assigned to the requesting cost center.
3. **Competitive Fairness:** Vendor selection must be free of undisclosed conflicts of interest and backed by documented competitive bidding at required thresholds.
4. **Physical Custody Traceability:** Every tangible asset delivered to EKA Tech premises must be formally received, inspected, tagged, and assigned to a named custodian or office location.

## 2. Spend Tiers, Quotes and Approval Authority Matrix

### 2.1 Order Value and Split-Order Prohibition
Approval and competitive quoting thresholds are determined by the total value of a single purchase requisition or related project rollout (such as outfitting a new team pod or refreshing departmental workstations), inclusive of freight, import duties, and installation fees. Deliberately dividing a hardware order into multiple smaller requisitions or sequential weekly invoices to bypass the three-quote threshold or executive sign-off is strictly prohibited and flagged automatically by ERP procurement analytics.

### 2.2 Approval Matrix and Competitive Bidding Table
Select one matrix row based on the full requisition value in Section 2.1, including fractional dollars. For orders above $75,000, the scored RFQ still requires at least three quotes under Section 2.3, with the Legal and Procurement Committee reviews and the final CFO and CEO approvals listed in the highest row.

| Total Requisition Value (USD) | Competitive Quote Requirement | Operational Verification | Final Financial Approval Authority | Contracting Instrument |
|---|---|---|---|---|
| Up to $1,000 | Standard catalog pricing | Department Manager | Department Manager | Approved Catalog Order / PO |
| Over $1,000 through $5,000 | Minimum 2 vendor quotes recommended | IT Assets or Facilities Review | Department Manager + Finance Controller | Purchase Order |
| Over $5,000 through $25,000 | Minimum 3 competitive vendor quotes required | IT Assets / Facilities + Procurement Review | Department VP + Finance Controller | Purchase Order + Warranty Terms |
| Over $25,000 through $75,000 | Minimum 3 competitive vendor quotes (Formal RFQ) | IT / Facilities + Legal Supply Agreement Review | Finance VP + Department VP | Countersigned Supply Agreement + PO |
| Above $75,000 | Formal RFQ with total-cost scoring matrix | Legal + Procurement Committee | CFO + CEO dual approval | Formal Contract + PO |

### 2.3 Mandatory Three-Quote Threshold
Any hardware or office asset purchase exceeding $5,000 per order or bundled project rollout requires a minimum of 3 competitive vendor quotes from independent authorized resellers or manufacturers. Each quote must itemize unit pricing, hardware specifications, warranty duration (minimum 3-year next-business-day onsite warranty for enterprise laptops), lead time, and delivery charges. Requisitioners must attach all three written quotes and a brief vendor selection rationale inside the EKA Procurement Portal before Finance will release a Purchase Order.

## 3. Capitalization Thresholds and Asset Depreciation Schedule

### 3.1 Capitalization vs. Immediate Expense Policy
Tangible assets with a single-unit acquisition cost (including non-refundable taxes and direct setup charges) of **$1,000 USD or more** and an expected useful life exceeding 12 months are capitalized on EKA Tech's balance sheet as Fixed Assets. For purchases denominated in VND or other currencies, convert to USD at the corporate Treasury rate effective on the asset recognition date using exact decimal arithmetic (avoiding binary floating-point rounding) and compare the **unrounded** converted USD amount against the $1,000 threshold (exactly $1,000.00 qualifies if useful life exceeds 12 months; 25,000,000 VND is only an illustrative equivalent at 25,000 VND/USD, not an independent threshold). Rounding to two decimal places (`ROUND_HALF_UP`) applies only for display in policies and financial reports and never changes capitalization classification. Peripherals, cables, keyboards, headsets, and minor office fixtures costing under $1,000 per unit (or with a useful life of 12 months or less) are expensed immediately to departmental OpEx upon receipt, though trackable IT peripherals above $250 remain logged in the IT inventory register for theft prevention.

### 3.2 Straight-Line Depreciation Schedule
Capitalized hardware and office assets are depreciated using the straight-line method beginning in the month the asset is placed into service, assuming zero residual salvage value unless otherwise approved by the Finance Controller. Standard useful-life schedules are strictly enforced as follows:

| Asset Category | Typical Examples | Capitalization Threshold | Depreciation Period | Monthly Straight-Line Rate |
|---|---|---|---|---|
| Laptops & Personal Workstations | MacBook Pro, ThinkPad, Linux workstations, tablets | >= $1,000 per unit | 36 months (3 years) | 2.78% / month |
| Servers & Core Network Gear | Rack servers, enterprise firewalls, core switches | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Office Furniture & Fixtures | Ergonomic desks, task chairs, conference tables, cabinets | >= $1,000 per unit/set | 60 months (5 years) | 1.67% / month |
| Audio-Visual & Office Appliances | Conference room displays, projectors, commercial printers | >= $1,000 per unit | 48 months (4 years) | 2.08% / month |
| Leasehold Improvements | Partition build-outs, structured cabling, access doors | >= $2,500 per project | Shorter of 60 months or remaining lease term | Varies by lease term |

Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops and 60 months for office furniture across all corporate subsidiaries. The monthly rates shown in the table (2.78%, 2.08%, and 1.67%) are rounded two-decimal display figures only; actual depreciation is computed from the exact straight-line formula (`acquisition_cost / useful_life_months`) rather than using the rounded display percentage as an authoritative multiplier. Any deviation from these useful lives requires written authorization from the Finance Controller and disclosure in annual financial statement footnotes.

## 4. Receiving, Mandatory Asset Tagging and Custody Controls

### 4.1 Three-Way Match Receiving Protocol
All physical shipments must be delivered to EKA Tech's designated office receiving desk or IT depot unless remote home-office delivery is pre-approved for distributed employees. Receiving staff inspect packages for physical transit damage, count quantities against the packing slip, and log a Goods Receipt Note (GRN) in the ERP system within 1 business day. Accounts Payable processes supplier payment only after completing a strict three-way match across the approved Purchase Order, Goods Receipt Note, and supplier tax invoice.

### 4.2 Mandatory 48-Hour Asset Tagging Rule
To maintain real-time fixed-asset visibility and prevent unrecorded inventory shrinkage, every capitalized hardware device and office asset must undergo physical asset tagging within 48 hours of receipt at EKA Tech facilities. IT Operations (for computing hardware) or Facilities Administration (for furniture and office fixtures) affixes a tamper-evident barcode/QR asset tag to a visible non-removable surface and records the tag ID, serial number, PO reference, acquisition cost, warranty end date, and assigned custodian in the Enterprise Fixed Asset Register.

No laptop, monitor, or mobile test device may be handed over to an employee until asset tagging is completed and the employee digitally signs the Equipment Custody Acknowledgment. For direct-to-home deliveries to remote staff, IT ships pre-tagged units or requires remote employees to submit serial number verification photos within 48 hours of carrier delivery confirmation.

### 4.3 Semi-Annual Physical Inventory Audit
Finance and IT Operations jointly conduct a physical fixed-asset verification count every June and December, reconciling physical barcode scans against the ERP Fixed Asset Register. Unaccounted assets with net book value exceeding $500 must be investigated within 10 business days, and verified losses require a formal Asset Write-Off Memo signed by the Finance Controller and Department Head.

## 5. Vendor Onboarding, Offboarding Return, Disposal and Exceptions

### 5.1 Vendor Onboarding and Conflict of Interest
Hardware and office equipment suppliers must complete EKA Tech's Vendor Onboarding Packet prior to Purchase Order issuance, including tax registration documents, verified corporate bank details confirmed via independent callback, and authorized reseller certificates where applicable. Employees with any financial interest or close family relationship with a bidding hardware supplier must declare a Conflict of Interest in writing and step back from quote evaluation and receiving sign-off.

### 5.2 Employee Offboarding, Refresh and Responsible Disposal
Standard employee laptops become eligible for scheduled refresh after 36 months of active service. Upon employment termination or transfer, employees must return all assigned EKA Tech hardware to IT Operations on or before their final working day; failure to return company assets triggers formal recovery steps in coordination with HR and Legal. Decommissioned IT assets must undergo certified NIST 800-88 data wiping before authorized resale, charitable donation, or certified e-waste recycling. All fixed-asset disposals require an approved Asset Retirement Form so Finance can remove the asset and record any gain or loss on disposal.

### 5.3 Sole-Source Exceptions and Record Retention
Requests to waive the 3-quote requirement for hardware orders exceeding $5,000 require a documented Sole-Source Justification Form demonstrating proprietary system compatibility, urgent infrastructure failure recovery, or landlord-mandated building contractors. Sole-source waivers up to $25,000 require Finance Controller approval; waivers above $25,000 require Finance VP sign-off. All POs, vendor quotes, Goods Receipt Notes, asset tagging logs, and disposal certificates are retained in Finance archives for a minimum of 10 years to satisfy statutory audit and tax depreciation inspection mandates.

```

---

## FIN-AUD-001

```markdown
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

```

---

## MGT-GOV-001_v2

```markdown
---
fixture_id: MGT-GOV-001
title: "Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành"
language: vi
group_slugs: ["management"]
version: 2
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành

**Mã tài liệu:** `MGT-GOV-001` | **Phiên bản:** 2.0 | **Ngày hiệu lực:** 01/01/2026 | **Thay thế:** Phiên bản 1.0 (01/01/2025) | **Đơn vị ban hành:** Ban Điều hành & Ủy ban Rủi ro | **Nhóm quyền:** `management`

## 1. Bối cảnh cập nhật và định hướng kiểm soát năm 2026

Phiên bản 2.0 thay thế hoàn toàn Phiên bản 1.0 kể từ ngày 01/01/2026 nhằm đồng bộ hóa cơ chế kiểm soát nội bộ với chiến lược giai đoạn 2026–2028 của EKA Tech, bao gồm thương mại hóa trụ cột Nền tảng AI, mở rộng thị trường châu Á — Thái Bình Dương (APAC) và đạt chứng nhận bảo mật quốc tế. Khung phân quyền mới nới rộng tính chủ động cho giao dịch trung bình nhưng siết chặt thẩm định pháp lý đối với hợp đồng đối tác giá trị lớn hoặc cam kết dài hạn.

### 1.1 Điểm sửa đổi trọng tâm so với Phiên bản 1.0

1. **Nâng ngưỡng và bắt buộc đồng phê duyệt CEO + Legal:** Hợp đồng đối tác có tổng giá trị trên 500 triệu VND hoặc kỳ hạn trên 24 tháng bắt buộc có đồng phê duyệt của Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal), thay thế ngưỡng 300 triệu VND chỉ yêu cầu CEO của năm 2025.
2. **Ủy ban Rủi ro họp định kỳ hàng tháng:** Chuyển nhịp rà soát rủi ro điều hành từ hàng quý sang họp Ủy ban Rủi ro (Executive Risk Committee) định kỳ mỗi tháng nhằm bám sát rủi ro AI, bảo mật dữ liệu và mở rộng APAC.
3. **Thẩm định bảo mật bắt buộc với nhà cung cấp xử lý dữ liệu:** Mọi hợp đồng nhà cung cấp tiếp cận dữ liệu nội bộ hoặc dữ liệu khách hàng đều phải qua bước đánh giá của CISO cùng Pháp chế không phụ thuộc giá trị hợp đồng.

## 2. Ma trận phân quyền phê duyệt điều hành (Phiên bản 2026)

Ngưỡng giá trị được tính theo Tổng giá trị hợp đồng (Total Contract Value — TCV) trước thuế GTGT trong toàn bộ kỳ hạn cam kết. Hệ thống ERP tự động cộng dồn giao dịch theo từng đối tác trong 12 tháng để ngăn chặn hành vi chia nhỏ đơn hàng. Khi tiêu chí giá trị và tiêu chí kỳ hạn dẫn tới hai cấp phê duyệt khác nhau, luôn áp dụng cấp kiểm soát cao hơn. Phê duyệt quản trị theo ma trận này phải được đáp ứng đồng thời với quy trình mua sắm (`FIN-PRC-001`, `FIN-PRC-002`) và kiểm soát thanh toán (`FIN-AUD-001`); phê duyệt ở một quy trình không mặc nhiên thay thế quy trình còn lại.

| Nhóm quyết định | Điều kiện / Ngưỡng áp dụng | Cấp đề xuất | Cấp thẩm định | Cấp phê duyệt cuối |
| :--- | :--- | :--- | :--- | :--- |
| Tuyển dụng mới trong định biên | Chuyên viên đến Quản lý cấp trung | Trưởng bộ phận | Nhân sự (HR) | VP phụ trách khối + Giám đốc Nhân sự (VP + HR) |
| Tuyển dụng ngoài định biên hoặc cấp lãnh đạo | Ngoài kế hoạch năm hoặc cấp Director trở lên | VP phụ trách khối | HR & CFO | Tổng Giám đốc (CEO) |
| Hợp đồng đối tác / nhà cung cấp cấp 1 | Giá trị <= 200 triệu VND và kỳ hạn <= 12 tháng | Trưởng bộ phận | Mua sắm | VP phụ trách khối |
| Hợp đồng đối tác / nhà cung cấp cấp 2 | Trên 200 đến 500 triệu VND và kỳ hạn <= 24 tháng, hoặc giá trị <= 200 triệu VND và kỳ hạn trên 12 đến 24 tháng | Trưởng bộ phận | CFO & Pháp chế | VP phụ trách khối + CFO |
| Hợp đồng đối tác / nhà cung cấp trọng yếu | Giá trị > 500 triệu VND hoặc kỳ hạn > 24 tháng | VP phụ trách khối | CFO & CISO (nếu có dữ liệu) | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Hợp đồng khách hàng điều khoản đặc thù | Giá trị > 1 tỷ VND hoặc sửa giới hạn bồi thường | VP Kinh doanh (CRO) | CFO & CISO | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Cam kết hạ tầng Cloud / API mô hình AI | Tổng cam kết > 500 triệu VND hoặc kỳ hạn > 24 tháng | CTO / VP Kỹ thuật | CFO & CISO | Tổng Giám đốc + Pháp chế (CEO + Legal) |
| Đầu tư CapEx lớn hoặc lập công ty con APAC | Trên 2 tỷ VND hoặc thành lập pháp nhân mới | Ban Điều hành | CFO & Pháp chế | Hội đồng quản trị |

### 2.1 Quy định đồng phê duyệt hợp đồng đối tác vượt ngưỡng hoặc dài hạn

Từ ngày 01/01/2026, mọi hợp đồng đối tác có giá trị trên 500 triệu VND hoặc có kỳ hạn trên 24 tháng bắt buộc phải được đồng phê duyệt bởi Tổng Giám đốc và Bộ phận Pháp chế (CEO + Legal) trước khi ký kết. Quy định này bao trùm hợp đồng đối tác phân phối APAC, hợp đồng hạ tầng đám mây, bản quyền phần mềm và hợp đồng tích hợp công nghệ.

Bộ phận Pháp chế thẩm định độc lập điều khoản giới hạn trách nhiệm, sở hữu trí tuệ, thỏa thuận xử lý dữ liệu (DPA), luật điều chỉnh và quyền chấm dứt sớm. Hệ thống quản lý hợp đồng không cho phép chuyển bước ký của Tổng Giám đốc nếu thiếu xác nhận thẩm định và chữ ký điện tử của Pháp chế.

### 2.2 Kiểm soát tuyển dụng và giới hạn ủy quyền

Phê duyệt tuyển dụng mới trong định biên vẫn áp dụng cơ chế đồng phê duyệt VP + HR nhằm giữ tỷ lệ quỹ lương đúng ngân sách. Riêng tuyển dụng tại khu vực APAC phải bổ sung rà soát khung lương và nghĩa vụ lao động sở tại. Ủy quyền phê duyệt tạm thời chỉ có hiệu lực tối đa 14 ngày lịch và không cho phép chuyển thẩm quyền Pháp chế sang bộ phận kinh doanh hoặc kỹ thuật.

## 3. Cơ cấu và nhịp họp hàng tháng của Ủy ban Rủi ro điều hành

Phiên bản 2.0 chính thức hóa Ủy ban Rủi ro điều hành (Executive Risk Committee — ERC) gồm Tổng Giám đốc (Chủ tịch), CFO, CTO, CISO, Trưởng Pháp chế và COO.

### 3.1 Lịch họp định kỳ mỗi tháng và tiêu chí cảnh báo

Ủy ban Rủi ro điều hành họp định kỳ mỗi tháng một lần vào thứ Năm tuần đầu tiên của tháng để rà soát toàn diện các chỉ báo rủi ro trọng yếu (KRI) và theo dõi tiến độ khắc phục. Khi xảy ra sự cố an ninh mạng mức độ cao hoặc tranh chấp lớn, Chủ tịch Ủy ban triệu tập họp khẩn trong vòng 24 giờ.

| Hạng mục rà soát | Tần suất | Đơn vị báo cáo | Tiêu chí cảnh báo đỏ (Red Trigger) |
| :--- | :--- | :--- | :--- |
| An toàn thông tin, ACL & lộ trình ISO/SOC 2 | Mỗi tháng | CISO & VP Kỹ thuật | Lỗ hổng Critical quá hạn 72 giờ hoặc trễ mốc kiểm toán > 2 tuần |
| Rủi ro pháp lý, DPA & hợp đồng APAC | Mỗi tháng | Pháp chế (Legal) | Hợp đồng trọng yếu thiếu DPA hoặc tranh chấp > 200 triệu VND |
| Chất lượng & an toàn Nền tảng AI | Mỗi tháng | CTO & Khối AI | Phát sinh bất kỳ lỗi rò rỉ ACL hoặc sai trích dẫn vượt ngưỡng kiểm thử |
| Thanh khoản, công nợ & tập trung doanh thu | Mỗi tháng | CFO | Một khách hàng > 15% tổng ARR hoặc nợ quá hạn 60 ngày > 8% |
| Ngoại lệ phân quyền (DoA Exceptions) | Mỗi tháng | COO & Kiểm soát nội bộ | Có giao dịch ký trước khi hoàn tất phê duyệt hệ thống |

## 4. Lưu vết kiểm toán, chế tài và chuyển tiếp hiệu lực

Toàn bộ lịch sử phê duyệt hợp đồng và biên bản họp hàng tháng của Ủy ban Rủi ro được lưu trữ mã hóa ở mức `Confidential` tối thiểu 5 năm phục vụ kiểm toán SOC 2 Type II. Hành vi cố ý bỏ qua đồng phê duyệt CEO + Legal cho hợp đồng trên 500 triệu VND hoặc kỳ hạn trên 24 tháng chịu kỷ luật nghiêm đến mức chấm dứt hợp đồng lao động. Hợp đồng đã ký hợp lệ trước 01/01/2026 giữ nguyên đến hết kỳ hạn gốc; mọi phụ lục gia hạn hoặc điều chỉnh giá trị ký từ 01/01/2026 áp dụng đầy đủ Phiên bản 2.0 này.

```
