---
fixture_id: ENG-SEC-001
title: "Engineering Security Incident Escalation and Vulnerability SLA Playbook"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-SEC-001: Engineering Security Incident Escalation and Vulnerability SLA Playbook

**Document Code:** ENG-SEC-001  
**Owner:** Application Security (AppSec) & Infrastructure Security Engineering (EKA Tech)  
**Scope:** All production and staging software repositories, container base images, Kubernetes clusters, cloud IAM identities, CI/CD runners, and third-party open-source dependencies maintained by EKA Tech Engineering.  
**Related Policies:** GEN-IT-001 (General Corporate IT Acceptable Use and Endpoint Security Policy), ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-AI-001 (AI Model Usage and Data Protection Policy).

## 1. Purpose and Distinction from Corporate IT Policy

This playbook defines the technical vulnerability remediation Service Level Agreements (SLAs), secret leak containment windows, CVE triage tooling, and security incident escalation workflows specifically for **EKA Tech engineering infrastructure and software supply chains**.

Whereas `GEN-IT-001` covers corporate employee laptops, phishing reporting, Wi-Fi usage, and physical badge security for all staff, `ENG-SEC-001` governs server-side codebases, cloud secrets, container vulnerabilities, API authentication flaws, and multi-tenant ACL boundary breaches. Any security event touching production workloads, source code repositories, or customer knowledge corpora MUST follow `ENG-SEC-001` rather than generic IT helpdesk tickets.

## 2. Vulnerability Remediation SLAs (CVSS v3.1)

Vulnerabilities discovered via automated SCA/container scanners (Trivy, Dependabot, Snyk), SAST pipelines (Semgrep), external penetration tests, or responsible disclosure reports are scored using **CVSS v3.1 Base Score** adjusted by AppSec exploitability context (e.g., internet-facing ingress vs. isolated batch worker).

### 2.1 Mandatory Patching SLA Matrix

| Severity Tier | CVSS v3.1 Score Range | Remediation SLA (Production) | CI / Merge Gate Action | Escalation Code |
| :--- | :--- | :--- | :--- | :--- |
| **Critical** | **CVSS >= 9.0** (or active zero-day KEV) | Patch & deploy within **24 hours** | Immediate merge block + emergency hotfix | `SEC-VULN-901` |
| **High** | **CVSS 7.0 – 8.9** | Patch & deploy within **7 days** | Block new feature merges after day 5 | `SEC-VULN-701` |
| **Medium** | **CVSS 4.0 – 6.9** | Patch & deploy within **30 days** | Jira ticket auto-assigned to service owner | `SEC-VULN-401` |
| **Low** | **CVSS 0.1 – 3.9** | Patch within **90 days** (best effort) | Batched in quarterly dependency hygiene | `SEC-VULN-101` |
| **Secret Leak** | Any exposed API key, DB password, or private key | Revoke & rotate within **1 hour** | Auto-block commit + immediate PagerDuty | `SEC-LEAK-001` |

### 2.2 SLA Clock Start and Compensating Controls

The remediation clock begins the moment a confirmed finding is recorded in the EKA Vulnerability Registry (`vuln.internal.eka.tech`), not when a sprint planning meeting occurs.

If an upstream vendor has not released an official patch for a **Critical (`CVSS >= 9.0`)** vulnerability within the **24-hour** window, the owning squad and AppSec must deploy a verified compensating control within 24 hours—such as an Envoy WAF virtual patch rule, disabling the vulnerable endpoint or parser codec, or isolating network egress—and record a time-bound waiver signed by the Head of Security (maximum 7 days before mandatory re-review).

## 3. Secret Leak Response and 1-Hour Rotation Mandate

Exposed credentials represent an immediate breach risk because automated scraping bots harvest leaked keys from public registries, logs, and CI artifacts within minutes.

### 3.1 What Constitutes a Secret Leak (`SEC-LEAK-001`)

A secret leak occurs whenever any sensitive authentication material appears outside HashiCorp Vault or an authorized encrypted secret manager, including:

- Hardcoded AWS IAM keys, PostgreSQL connection strings with passwords, JWT signing keys, LLM provider API keys, or OAuth client secrets committed to any Git branch (even private repositories or staging branches).
- Unredacted Bearer tokens, session cookies, or API keys printed to stdout/Loki logs (`ENG-OBS-001`) or pasted into Jira comments, Slack threads, or public AI assistants (`ENG-AI-001`).
- Container images baking `.env` files or TLS private keys into immutable OCI layers.

### 3.2 Mandatory 1-Hour Containment and Rotation Procedure

Upon detection by `gitleaks`, GitHub Secret Scanning, or manual report, the owning squad and Security On-Call MUST complete full revocation and credential rotation within **1 hour** (`SEC-LEAK-001`):

1. **Immediate Revocation (T+0 to T+15 min):** Revoke or disable the exposed credential at the issuing authority (AWS IAM, PostgreSQL `ALTER ROLE`, Vault dynamic lease revoke, or external API console) BEFORE attempting to clean Git history. Deleting a commit never invalidates a leaked secret.
2. **Generate and Deploy Replacement Secret (T+15 to T+40 min):** Issue a fresh high-entropy credential directly into HashiCorp Vault (`vault kv put secret/prod/<service>/<key>`) and trigger External Secrets sync + rolling pod restart:
   ```bash
   eka-sec rotate \
     --env production \
     --secret-path "prod/rag-api/openai-key" \
     --incident-id "$SEC_INC_ID" \
     --verify-pods
   ```
3. **Audit Access Logs for Abuse (T+40 to T+60 min):** Query CloudTrail, PostgreSQL audit logs, or third-party billing/API access logs from leak timestamp to revocation timestamp to determine whether unauthorized usage occurred.
4. **History Purge and Post-Incident Check:** If committed to a Git branch, rewrite or prune the branch after revocation (`git filter-repo`) and verify `gitleaks` passes cleanly across the repository.

## 4. Engineering Security Incident Escalation Workflow

Security incidents require tighter confidentiality and forensic preservation than ordinary availability outages under `ENG-INC-004`.

### 4.1 Classification of Security Incidents

| Security Tier | Examples | Primary Channel | Notification Window |
| :--- | :--- | :--- | :--- |
| **SEC-1 (Critical)** | Active production intrusion, cross-tenant ACL bypass exposing confidential docs, RCE exploit, production KMS compromise | Private `#sec-inc-YYYYMMDD-<id>` (restricted ACL) | Immediate (<5 min) to AppSec On-Call, CISO/Head of Security, VP Eng |
| **SEC-2 (High)** | Production secret leak (`SEC-LEAK-001`), unexploited Critical CVE (`CVSS >= 9.0`) on internet-facing ingress, CI runner compromise | Private `#sec-inc-YYYYMMDD-<id>` | Within 15 min to AppSec On-Call + Service Owner |
| **SEC-3 (Moderate)** | Staging-only credential leak, blocked brute-force attempt, non-exploitable High CVE | `#eng-appsec-triage` | Within 4 business hours |

### 4.2 Escalation and Forensic Preservation Rules

When an engineer suspects a `SEC-1` or `SEC-2` event:

1. **Do NOT post exploit payloads, leaked tokens, or victim tenant filenames in public Slack channels** (`#general`, `#eng-prod-releases`, or open `#inc-*` rooms). Use the CLI to create a restricted security room:
   ```bash
   eka-sec escalate \
     --tier SEC-1 \
     --service auth-gateway \
     --summary "Suspected JWT claim bypass on group_slugs filter"
   ```
2. **Preserve Volatile Evidence First:** Before terminating compromised pods or rotating infected worker nodes, cordon the node (`kubectl cordon`) and capture memory/filesystem snapshots to the immutable forensics S3 bucket (`eka-sec-forensics-locked`) so root-cause timeline reconstruction remains intact.
3. **Contain Blast Radius:** Revoke compromised OAuth refresh families, apply emergency Envoy IP/JWT deny policies, or take the affected tenant API offline under joint authorization of the Security Incident Commander and VP of Engineering.

## 5. Automated Supply Chain Scanning and Triage CLI

All container images and Python/Node lockfiles are scanned continuously at three checkpoints: pull request CI (`ENG-GIT-001`), nightly registry re-scans against freshly published NVD/GHSA advisories, and runtime Kubernetes cluster admission.

Engineers can inspect open vulnerabilities and SLA countdowns for their squad's services using:

```bash
eka-sec vuln list \
  --owner-squad retrieval-core \
  --min-severity MEDIUM \
  --sort sla-remaining
```

If a scanner flags a false positive (for example, a vulnerable function inside a transitive library that is never imported or reachable at runtime), the service owner must submit a signed VEX (Vulnerability Exploitability eXchange) justification PR in `.security/vex.json`. VEX suppressions expire automatically after 60 days and require explicit AppSec engineer approval (`SEC-VEX-202`).

## 6. Compliance, Metrics, and Exception Governance

AppSec tracks SLA compliance weekly across all squads. Any squad carrying an overdue **Critical (24h)** or **High (7-day)** vulnerability or an unrotated secret past **1 hour** enters automatic feature-deployment freeze in `ENG-DEP-002` until remediation deploys to production. Quarterly compliance summaries are supplied to external SOC 2 and ISO 27001 auditors.
