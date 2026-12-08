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
