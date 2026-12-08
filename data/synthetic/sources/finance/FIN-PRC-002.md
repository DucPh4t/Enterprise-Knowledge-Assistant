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

Consistent with this table, EKA Tech enforces a standard depreciation period of 36 months for laptops and 60 months for office furniture across all corporate subsidiaries. The monthly rates shown in the table (2.78%, 2.08%, and 1.67%) are rounded two-decimal display figures only (illustrative of the default zero-residual case); actual depreciation is computed from the exact straight-line formula `(acquisition_cost - approved_residual_value) / useful_life_months` (which simplifies to `acquisition_cost / useful_life_months` when `approved_residual_value = 0`) rather than using the rounded display percentage as an authoritative multiplier. The $2,500 per-project threshold in the table applies specifically to Leasehold Improvements, not as a general capitalization threshold across other asset categories. Any deviation from these useful lives requires written authorization from the Finance Controller and disclosure in annual financial statement footnotes.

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
