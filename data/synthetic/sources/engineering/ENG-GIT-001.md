---
fixture_id: ENG-GIT-001
title: "Git Branching, Code Review and CI Standards"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-GIT-001: Git Branching, Code Review and CI Standards

**Document Code:** ENG-GIT-001  
**Owner:** Engineering Productivity & Platform Architecture (EKA Tech)  
**Scope:** All application, infrastructure-as-code, ML pipeline, and shared library Git repositories owned by EKA Tech under the `github.com/eka-tech-internal` organization.  
**Related Policies:** ENG-DEP-001 (Staging Environment Deployment Runbook), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook).

## 1. Purpose and Engineering Principles

This standard establishes unified source control workflows, pull request size guidelines, code review expectations, merge strategies, and automated continuous integration (CI) quality gates across all EKA Tech engineering squads. High-velocity delivery depends on small, reviewable changes integrated continuously into a healthy trunk rather than long-lived diverging feature branches that accumulate painful merge conflicts and hidden regressions.

Every repository under `eka-tech-internal` is bootstrapped with a standardized `.github/workflows/ci-core.yml` and branch protection ruleset managed via Terraform so policy enforcement is consistent across Python, TypeScript, and Go codebases.

## 2. Trunk-Based Pull Request Workflow

EKA Tech uses a **trunk-based pull request (PR) flow** centered on short-lived branches that integrate rapidly into `main` (and sync through `develop` for staging integration under `ENG-DEP-001`).

### 2.1 Branch Naming and Lifetime Conventions

All changes—including bug fixes, refactors, documentation updates, and infrastructure definitions—must be developed on short-lived branches created from an up-to-date trunk and submitted via pull request. Direct commits to protected branches (`main`, `develop`, `release/*`) are strictly blocked (`GIT-PROT-001`).

Branch names must follow the pattern `<type>/<jira-key>-<short-kebab-slug>`:

- `feat/EKA-4120-hybrid-reranker-timeout` for new product capabilities.
- `fix/EKA-4188-acl-group-cache-invalidation` for defect corrections.
- `chore/EKA-4205-upgrade-psycopg-3-2` for dependency, build, or tooling maintenance.
- `hotfix/INC-20260214-01-pool-leak` for authorized production emergency fixes.

Feature branches should stay alive for **no longer than 3 business days**. Large multi-week initiatives must be decomposed into incremental, behind-feature-flag pull requests using dark launches (`eka-flag`) rather than accumulating thousands of lines on a long-lived epic branch.

### 2.2 Squash Merge Strategy and Commit History

All pull requests targeting `main` and `develop` MUST be integrated using **squash merge** (`GIT-MRG-002`). Standard merge commits and multi-commit rebase merges are disabled in repository settings so the trunk history remains linear, atomic, and cleanly revertible (`git revert <single-sha>`).

The final squashed commit title must adhere to Conventional Commits (`<type>(<scope>): <imperative summary> (#<pr-number>)`), for example:

```text
feat(retrieval): enforce per-tenant RRF fusion weight bounds (#842)
```

### 2.3 Signed Commits Policy

Cryptographic commit signing via GPG or SSH keys (`git commit -S`) is **optional** for routine day-to-day feature commits and pull request branches so contributor onboarding friction remains low. However, automated release tags (`vMAJOR.MINOR.PATCH`) produced by the CI release bot are cryptographically signed with our hardware-backed release key, and engineers working on security-critical authentication or key-management packages (`auth-gateway`, `kms-signer`) are encouraged—though not hard-blocked—to enable local SSH commit signing (`gpg.format = ssh`).

## 3. Pull Request Sizing and Code Review Standards

Code review is our primary mechanism for catching subtle architectural flaws, authorization leaks, and maintainability issues before code reaches staging.

### 3.1 Recommended Maximum PR Size (`400 Lines`)

To preserve reviewer attention and defect detection accuracy, the **recommended maximum PR size is 400 lines of net changed code** (additions plus deletions, excluding auto-generated lockfiles such as `package-lock.json`, `uv.lock`, compiled OpenAPI snapshots, and synthetic test fixtures).

- **<= 200 lines (Ideal):** Typically reviewed within 2 business hours with high feedback fidelity.
- **201–400 lines (Acceptable):** Standard ceiling for self-contained features with unit tests.
- **> 400 lines (`GIT-SIZE-WARN`):** The PR bot automatically attaches the `size/XL` label and posts a warning requesting the author to split the change into stacked PRs (e.g., schema migration PR -> backend service PR -> frontend wiring PR) or justify why the diff is atomic (such as a mechanical lint/formatter sweep).

### 3.2 Reviewer Responsibilities and Turnaround SLA

- **Initial Review Turnaround:** Reviewers should provide their first substantive pass within **4 business hours** during `09:00–18:00 ICT` so authors are not context-switching across stale branches.
- **Blocking vs. Non-Blocking Comments:** Reviewers must prefix comments cleanly using Conventional Comments (`blocker:`, `suggestion:`, `nit:`, `question:`). Authors are only required to resolve `blocker:` threads before merge; `nit:` items should never stall a release-critical PR.
- **Mandatory Security & ACL Verification:** On any PR touching database queries, FastAPI dependencies, or document retrieval endpoints, reviewers must explicitly verify that tenant and ACL group filters are enforced at the query layer rather than post-filtered in UI code.

### 3.3 Pull Request Description Template

Every PR description must complete four concise sections:

1. **Context & Ticket Link:** Why the change exists and link to the Jira issue or RFC.
2. **Implementation Summary:** Key architectural choices, new config flags, or schema adjustments.
3. **Verification Evidence:** Exact test commands executed locally (`pytest`, `vitest`, `eka-ci verify`) and sample outputs or UI screenshots where applicable.
4. **Rollback Impact:** Explicit confirmation of whether reverting the squashed commit is safe without manual data cleanup.

## 4. Continuous Integration (CI) Quality Gates

Every push to a pull request branch executes the mandatory CI workflow. No pull request may be squash-merged until all required status checks pass with exit code `0`.

### 4.1 Core CI Pipeline Stages

1. **Static Analysis & Formatting (`lint` / `typecheck`):** Runs `ruff check`, `ruff format --check`, and `mypy --strict` for Python services; `eslint` and `tsc --noEmit` for TypeScript frontends. Zero warnings are permitted on modified files.
2. **Secret and Dependency Scanning (`sec-scan`):** Executes `gitleaks detect --redact` across the PR commit range (`GIT-SEC-004`) and scans dependency manifests for `CRITICAL` CVEs per `ENG-SEC-001`.
3. **Unit & Contract Tests (`unit-test`):** Runs fast, deterministic in-memory and Testcontainers unit suites with network egress disabled. Flaky tests quarantined under `@pytest.mark.flaky` do not satisfy coverage requirements and must be fixed within 5 business days.
4. **Coverage Enforcement (`coverage-gate`):** Computes line and branch coverage on modified and core modules.

### 4.2 Unit Test Coverage Gate (`80%` on Core Modules)

All core backend and domain modules—defined in `.coveragerc` as `backend/app/retrieval/**`, `backend/app/auth/**`, `backend/app/ingestion/**`, `backend/app/policies/**`, and `packages/core-sdk/src/**`—must maintain a strict **minimum 80% unit test coverage gate** (`GIT-COV-005`).

```bash
eka-ci test \
  --scope core \
  --coverage-min 80 \
  --fail-under-diff 80 \
  --junit-out reports/junit.xml
```

If a pull request causes overall core module coverage to drop below `80%`, or introduces newly added core code with less than `80%` diff coverage, CI fails automatically with exit code `1` (`GIT-COV-005`). Non-core boilerplate directories (such as database migration scripts under `migrations/versions/` and CLI display formatters) are excluded from the 80% hard gate but still subject to integration testing.

## 5. CI Performance Budgets and Local Pre-Commit Tooling

Slow CI pipelines encourage engineers to batch changes into oversized PRs. Platform Productivity enforces a **p90 CI wall-clock budget of 8 minutes** per pull request using remote Docker layer caching, split parallel pytest shards (`pytest -n auto --dist loadscope`), and incremental TypeScript build caches.

Engineers are expected to install the repository pre-commit hooks during local workspace setup:

```bash
pre-commit install --hook-type pre-commit --hook-type commit-msg
eka-ci preflight --changed-only
```

Running `eka-ci preflight --changed-only` executes `ruff`, `mypy`, `gitleaks`, and targeted unit tests locally in under 30 seconds, catching 85% of avoidable CI failures before pushing to origin.

## 6. Error Codes and Policy Exception Process

When automated checks block a pull request, the GitHub Check Run reports a structured code:

- `GIT-PROT-001`: Direct push attempted to protected branch (`main` or `develop`). Re-submit via feature branch PR.
- `GIT-MRG-002`: Disallowed merge strategy (merge commit or rebase merge). Use Squash and Merge only.
- `GIT-SIZE-WARN`: Net diff exceeds recommended `400 lines`. Split PR or add written justification in description.
- `GIT-SEC-004`: Potential secret pattern detected by `gitleaks`. Rotate credential immediately under `ENG-SEC-001` and purge from branch history.
- `GIT-COV-005`: Core module unit test coverage fell below the `80%` gate. Add deterministic unit tests covering uncovered branches.

Temporary waivers of `GIT-COV-005` are granted exclusively during active `SEV-1` emergency hotfixes via the `ci-emergency-waiver` label applied by an Incident Commander; a follow-up test backfill ticket is automatically created with a 72-hour due date.
