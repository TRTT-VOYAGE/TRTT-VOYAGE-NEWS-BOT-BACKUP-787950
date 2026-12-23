# DIAMOND KING ENGINE — Mother Record

**Repository:** `TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950`  
**Repository ID:** `1432104320`  
**Owner namespace:** `TRTT-VOYAGE`  
**Default branch:** `main`  
**Visibility:** Public · **Archived:** No · **Fork:** No  
**Record status:** MOTHER PR OPEN — SOURCE REUSE BLOCKED PENDING LICENCE / PROVENANCE REVIEW  
**Owner:** ABU TAHER — Human Owner  
**AI collaborator:** DIAMOND KING ASSISTANT

> BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Purpose and source-of-truth boundary

This repository is a TRTT Voyage travel-news and backup workspace. Its checked-in Python code includes:
- `main.py` and `config.py`: topic selection, seen-item state, HTML generation and affiliate-link assembly.
- `html_safety.py`: HTML escaping and HTTP(S)-URL validation helpers used by the primary page builder.
- `generate_travel_news.py`: a separate guide-generation path with optional external AI/image providers and Blogger / Telegram handoff code.
- `BACKUP/`, `backup/` and `docs/BACKUP-INTEGRITY-AND-SAFE-RESTORE.md`: backup-related material and a documented integrity / restore procedure.
- `tests/`: repository-local test area (the test suite was not executed as part of this Mother-record change).

The repository remains the source of truth for its own code, content, configuration, tests and backup artefacts. The Engine connects by metadata, evidence and documented references only. This record does not copy source code, content archives, customer data, credentials or backup payloads into the Engine.

## 2. Identity, governance and eligibility

| Check | Observed result |
|---|---|
| GitHub repository identity | PASS — repository ID and canonical owner/name read from GitHub |
| Visibility / archive / fork | PASS — public, not archived, not a fork |
| Default branch | PASS — `main` |
| Root `AGENTS.md` | NOT FOUND |
| `LICENSE` | NOT FOUND |
| Source provenance / derivative reuse rights | BLOCKED — not established by this audit |
| Runtime publishing / backup operation | NOT VERIFIED |

The missing licence does not prevent this documentation-only record from describing observed repository structure. It does block approval to copy, vendor, redistribute or adapt repository source into another project until licence and provenance are resolved. No licence is inferred from public visibility.

## 3. Existing work and deduplication

The following existing PRs were individually read from GitHub and confirmed merged:

- [PR #3 — stop cleanly when no eligible news topics are configured](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950/pull/3)  
  Merge commit: `7de07151876685f8b2dddef3c2c87c0c1277b114`.
- [PR #4 — escape generated HTML and validate affiliate URLs](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950/pull/4)  
  Merge commit: `1e8591e8db6b3a00bb397004218e70e54da096d5`.
- [PR #7 — add backup integrity and safe-restore runbook](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950/pull/7)  
  Merge commit: `345d807d3ed64cdb2ed2702bebd385d99dec51ff`.

A live open-PR search returned no open PRs at the time of this audit. Closed PRs #1, #2, #5 and #6 were found in repository history but their merge outcomes were not independently reconciled here. This Mother PR is a new, distinct repository-onboarding record; it does not replace or reclassify prior work.

## 4. Engine integration contract

**Integration mode:** `reference_only`

**Product/source of truth:** this repository.

**Known references:**
- Repository: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950
- Backup runbook: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950/blob/main/docs/BACKUP-INTEGRITY-AND-SAFE-RESTORE.md
- Security guidance: https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-NEWS-BOT-BACKUP-787950/blob/main/SECURITY.md

**Declared / observed integration surfaces:** generated HTML output; environment-configured provider settings; optional Blogger and Telegram HTTP handoffs. These are source-code observations, not proof of working credentials, successful external delivery, or deployed services.

**Dependencies:** external services are referenced in source (AI/image providers, Blogger, Telegram and affiliate destinations). Exact versions, availability, account ownership, billing and operational contracts were not validated in this documentation task.

## 5. Risk and follow-up map

1. **Licence and provenance — BLOCKED:** resolve repository licence and source provenance before any cross-repository source reuse.
2. **Publishing-path safety — NOT TESTED:** `main.py` uses `html_safety.py`; the separate `generate_travel_news.py` path interpolates generated content into HTML. Review and test that path before enabling live publication.
3. **Secret handling — NOT VERIFIED:** source references environment variables; no secret values were accessed or copied. Confirm repository Actions secrets and local deployment configuration through authorized controls only.
4. **Backup integrity / restore — NOT TESTED:** the runbook is documentation, not evidence that a backup, checksum verification or isolated restore rehearsal has run.
5. **External delivery — NOT VERIFIED:** Blogger and Telegram code paths exist, but no live delivery was attempted.
6. **Automated tests / CI — NOT TESTED in this Mother PR:** no test command or workflow was executed for this documentation-only change.

## 6. Mother → Child → Grandchild lineage

- **Mother:** this PR establishes the canonical repository identity, ownership boundary, integration mode, evidence snapshot and follow-up risks.
- **Potential Child:** harden and test the separate `generate_travel_news.py` HTML output path, after a scoped code review.
- **Potential Child:** add a safe, reproducible backup-manifest verification test using synthetic fixtures only.
- **Grandchild:** only create follow-on work when a merged Child exposes a distinct dependency or acceptance requirement.

These are candidate tasks, not opened PRs or completed implementations. No two-child quota applies.

## 7. Evidence and acceptance

- Repository metadata and source files: read from the public GitHub repository.
- Existing PR merge states and merge SHAs: read from GitHub for PRs #3, #4 and #7.
- Existing open PR search: none returned at audit time.
- Mother record branch/file read-back: to be verified on the feature branch and in the PR.
- Automated tests: NOT TESTED.
- CI: NOT TESTED / no result claimed.
- Runtime, backup restore, Blogger, Telegram and deployment: NOT VERIFIED.

**Engine rule:** one repository → one canonical Mother PR → distinct evidence-backed Child work → integration by contract and reference, never by bulk source copying.

**Truth boundary:** this record is an onboarding and coordination artefact. It does not certify security, licensing, backups, publication, integrations or production readiness.
