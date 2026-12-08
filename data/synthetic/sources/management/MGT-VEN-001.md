---
fixture_id: MGT-VEN-001
title: "Strategic Vendor Risk Assessment and Data Processing Agreement Policy"
language: en
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# Strategic Vendor Risk Assessment and Data Processing Agreement Policy

**Document Control:** `MGT-VEN-001` | **Version:** 1.0 | **Effective Date:** January 1, 2026 | **Owner:** Chief Information Security Officer & General Counsel | **Audience:** Executive Management (`management`)

## 1. Policy Objective and Governance Scope

Third-party cloud infrastructure providers, artificial intelligence model hosts, observability platforms, identity suites, and specialized consulting firms form an integral extension of EKA Tech's enterprise delivery surface. While external vendors accelerate engineering velocity and APAC commercialization, unvetted suppliers introduce severe operational, security, and regulatory liability. This policy (`MGT-VEN-001`) establishes EKA Tech's mandatory risk tiering framework, onboarding due diligence gates, ongoing assurance reviews, and Data Processing Agreement (DPA) contractual standards.

This policy applies globally to every prospective and active vendor, SaaS tool, sub-processor, and independent contractor that either (a) accesses, processes, transmits, or stores EKA Tech corporate data or customer tenant data, (b) integrates into EKA Tech's production infrastructure or CI/CD pipelines, or (c) provides operational services whose disruption would impact customer service levels or financial reporting integrity. Shadow IT procurement via corporate credit cards without completing vendor risk intake is strictly prohibited.

### 1.1 Core Third-Party Governance Principles

1. **Risk-Proportional Assurance:** Security review depth, contractual protections, and reassessment frequency scale directly with data sensitivity and operational criticality rather than invoice amount alone.
2. **No Data Flow Before DPA Execution:** Zero production customer data, Confidential internal records, or employee personal data may be transmitted to a third party until a compliant Data Processing Agreement is countersigned by Legal.
3. **Zero Training on Customer or Corporate Data:** All AI, LLM inference, analytics, and search sub-processors must contractually warrant zero retention for model training and strict logical tenant isolation.
4. **Continuous Lifecycle Accountability:** Every approved vendor is assigned an internal Executive Business Owner accountable for annual reassessment completion, access revocation upon termination, and sub-processor change approvals.

## 2. Vendor Risk Tiering Framework

During procurement intake, the Security Risk team and Procurement Office jointly assign every vendor into one of three risk tiers (Tier-A, Tier-B, or Tier-C) based on data classification exposure, production connectivity, business continuity dependency, and annual contract value. Where criteria span multiple tiers, the highest applicable risk tier governs automatically.

| Vendor Risk Tier | Qualification Criteria | Onboarding Security Review | Ongoing Assurance Cadence | Required Executive Approval |
| :--- | :--- | :--- | :--- | :--- |
| Tier-A (Critical / High Risk) | Processes customer tenant data, Restricted/Confidential internal data, hosts production infrastructure or AI APIs, or annual spend > 500M VND | Full security questionnaire, architecture & encryption review, SOC 2 Type II / ISO 27001 verification, Legal DPA & CISO sign-off | Mandatory annual SOC 2 Type II or ISO/IEC 27001 review + quarterly sub-processor monitoring | CEO + Legal + CISO (per `MGT-GOV-001` v2) |
| Tier-B (Moderate Risk) | Processes Internal business data (non-customer), integrates via scoped OAuth/API with corporate SaaS, or spend 100M–500M VND | Standard security checklist, independent pen-test summary or compliance attestation, Legal DPA if personal data involved | Biennial (every 24 months) security review or triggered upon major service change | VP Business Owner + CFO + CISO |
| Tier-C (Low Risk) | Public data only, no system integration, no personal or customer data access, and annual spend <= 100M VND | Streamlined procurement verification and standard terms review | Reviewed at contract renewal | Department Head + Procurement |

### 2.1 Mandatory Annual Assurance for Tier-A Vendors

All Tier-A vendors require an annual SOC 2 Type II or ISO/IEC 27001 review conducted by EKA Tech's Information Security team no later than thirty calendar days prior to the vendor's renewal window or attestation expiration date. During the annual review, the vendor must furnish:

- A current, unaltered SOC 2 Type II audit report (covering at minimum Security, Availability, and Confidentiality Trust Services Criteria) or an accredited ISO/IEC 27001:2022 certificate accompanied by the Statement of Applicability (SoA).
- A formal bridge letter covering any gap exceeding 90 days between the audit period end date and EKA Tech's review date.
- Summary results of the vendor's most recent independent third-party penetration test and evidence that all Critical and High findings were remediated within contractual timelines.
- An updated list of fourth-party sub-processors, hosting regions, and business continuity test summaries.

If a Tier-A vendor fails to provide valid SOC 2 Type II or ISO/IEC 27001 evidence, discloses qualified audit opinions with unmitigated control exceptions, or refuses remediation milestones, the CISO must escalate the vendor to the Monthly Executive Risk Committee within 15 business days with an exit or compensating-control plan.

## 3. Mandatory Data Processing Agreement (DPA) Standards

Whenever a vendor processes personal data of EKA Tech employees, corporate contacts, or enterprise customer tenants, EKA Tech's standard Data Processing Agreement (or an approved vendor DPA redlined by Legal to meet equivalent protections) must be executed alongside the Master Services Agreement.

### 3.1 Non-Negotiable Contractual Clauses

Legal counsel will reject any vendor DPA that omits or materially weakens the mandatory protections summarized below.

| DPA Clause Domain | Mandatory EKA Tech Standard | Deviation / Escalation Authority |
| :--- | :--- | :--- |
| Breach Notification SLA | Mandatory 72-hour breach notification clause from vendor discovery of any confirmed or reasonably suspected security incident affecting EKA Tech or customer data | Non-negotiable (no waiver permitted; target 24–48h for Tier-A, strict maximum 72 hours) |
| Data Usage & AI Restriction | Processing strictly limited to documented instructions; explicit prohibition on selling data or training foundation/ML models on EKA Tech inputs or outputs | Non-negotiable |
| Encryption & Access Controls | AES-256 encryption at rest, TLS 1.3 in transit, strict RBAC, MFA for vendor privileged personnel, and tenant logical isolation | CISO written compensating-control exception only |
| Sub-Processor Governance | Minimum 30 calendar days advance written notice before adding or replacing sub-processors, with right to object and terminate without penalty | General Counsel only |
| Data Residency & Cross-Border Transfers | Explicit hosting region lock (e.g., Vietnam or Singapore APAC cluster) and Standard Contractual Clauses / regional transfer safeguards | General Counsel + CISO |
| Deletion & Return at Termination | Certified secure deletion or return of all data and backups within 30 calendar days of contract termination, accompanied by written deletion certificate | General Counsel only |
| Audit & Inspection Rights | Annual right to review independent audit reports (SOC 2 / ISO 27001) and conduct targeted forensic audit following a material security incident | CISO + General Counsel |

### 3.2 Enforcement of the 72-Hour Breach Notification Clause

A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception. To ensure EKA Tech can uphold its own enterprise customer commitments and statutory privacy obligations across Vietnam Decree 13/2023/ND-CP, Singapore PDPA, and global frameworks, every vendor DPA must obligate the supplier to notify `security-incidents@ekatech.example` within no more than 72 hours of becoming aware of a personal data or confidential data breach.

Notification payloads must specify the incident discovery timestamp, affected systems and data categories, estimated record counts, containment steps already executed, and a named 24/7 vendor incident contact. Vendors attempting to delay notification clocks until "full forensic completion" or "final root-cause confirmation" will not pass Legal redline clearance.

## 4. Vendor Onboarding Workflow and Lifecycle Governance

Onboarding any Tier-A or Tier-B supplier follows a sequential four-gate workflow tracked inside EKA Tech's Procurement and Vendor Risk Portal:

1. **Gate 1 — Business Justification and Intake:** The sponsoring Business Owner submits functional scope, data types processed, integration architecture, expected annual spend, and exit switching costs.
2. **Gate 2 — Security and Privacy Assessment:** Information Security assigns the vendor tier, evaluates SOC 2 Type II / ISO 27001 artifacts, inspects encryption and API permission scopes (enforcing least-privilege OAuth tokens), and logs any required pre-go-live remediation conditions.
3. **Gate 3 — Commercial and Legal Contracting:** Finance validates budget alignment and multi-year pricing caps while Legal negotiates the MSA, SLA credits, liability caps, and mandatory DPA containing the 72-hour breach notification clause.
4. **Gate 4 — Final Authorization and Provisioning:** Contracts meeting thresholds defined in `MGT-GOV-001` (v2) route to CEO + Legal sign-off. Only after executed signatures are uploaded does IT Operations provision production credentials, SSO federation, or network allow-lists.

### 4.1 Fourth-Party Risk and Sub-Processor Register

EKA Tech maintains a public-facing Enterprise Sub-Processor Register updated at least 30 days prior to authorizing any new Tier-A sub-processor touching customer data. When an existing Tier-A vendor notifies EKA Tech of a downstream fourth-party sub-processor change, the Security Risk team conducts an expedited 10-day impact evaluation. If the proposed fourth party operates in a prohibited jurisdiction or lacks baseline security controls, Legal exercises EKA Tech's contractual objection right immediately.

## 5. Offboarding, Access Revocation, and Policy Compliance

When a vendor relationship ends—whether through scheduled non-renewal, vendor consolidation, or termination for cause due to failed annual SOC 2 / ISO 27001 reviews—the Business Owner initiates formal offboarding at least 30 days before termination. IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration. Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days and archives it in the vendor compliance vault for five years.

Any employee onboarding an unapproved vendor that handles Internal, Confidential, or Restricted data without completing this review process violates EKA Tech corporate governance policy. Exception metrics and Tier-A annual review completion rates are reported monthly to the Executive Risk Committee and quarterly to the Board Audit and Risk review.
