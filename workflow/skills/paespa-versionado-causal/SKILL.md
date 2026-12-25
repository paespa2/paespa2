---
name: paespa-versionado-causal
description: >-
  Portable causal versioning system (vMAJOR.MINOR.PATCH + Cause -> Fix ->
  Verified Evidence -> Promotion Status) separated by project with an
  Unforgivable Errors Graveyard to prevent rework. Activate when versioning a
  release, closing an engineering round, auditing why a change happened, or
  recording a refuted hypothesis.
---

# Skill: Causal Versioning & Result Lineage (`paespa-versionado-causal`)

## When to Activate
- When closing an engineering round, certifying a new engine/model/template, or refuting a hypothesis with verified data.
- When asked *why* a version exists, *what failure it solved*, or *which legacy methods are prohibited*.

## Standard Rules (`vMAJOR.MINOR.PATCH`)
- **`MAJOR (vX.0.0)`:** Paradigm shift or structural bias fix that invalidates previous results.
- **`MINOR (vX.Y.0)`:** New verified capability, module, or round passing automated tests / OOS gates.
- **`PATCH (vX.Y.Z)`:** Bugfix, security patch, or contract hardening caught during tests or adversarial `/verify`.

## Mandatory 4-Field Causal Entry
1. **Cause / Problem Detected:** Exact failure, bias, or bottleneck that triggered the change.
2. **Solution / Change Applied:** Files, rules, architecture, or templates updated.
3. **Verified Evidence:** Exact isolated test count, adversarial check result, or OOS benchmark (zero invented numbers).
4. **Promotion Status:** `EXPERIMENTAL` | `VALIDADO` | `PRODUCCIÓN` | `LEGACY / PROHIBIDO`.

## Anti-Rework & Privacy Hygiene
- Keep **one separate ledger per project** linked from a master `VERSIONADO_MAESTRO.md` (zero cross-project contamination).
- Always log **failed/refuted hypotheses** in the project's **Unforgivable Errors Graveyard** so future agents never repeat dead ends.
- Enforce **2-layer privacy**: keep real metrics, accounts, and proprietary logic strictly in the private repository; keep only sanitized standards and templates in public repositories.
- Run `graphify update .` after updating ledgers. Never `git push` without explicit user approval.
