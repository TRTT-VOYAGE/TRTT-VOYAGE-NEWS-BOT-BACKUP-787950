# Backup Integrity and Safe-Restore Runbook

**Status:** Operational guidance only — no restore has been executed or verified by this document.

## Purpose

Provide a repeatable, low-risk procedure for checking a news-bot backup before relying on it, and for rehearsing recovery without publishing duplicate content or exposing credentials.

This runbook does not assume a particular database, hosting provider, scheduler, or backup format. Record the actual components used by this deployment before treating any step as complete.

## Safety rules

- Never commit, paste, print, or attach tokens, cookies, API keys, passwords, private feeds, or raw user data.
- Keep backup artifacts private when they contain credentials, unpublished content, personal data, or operational metadata.
- Do not restore directly over a live production instance during a rehearsal.
- Do not enable scheduled jobs, outbound notifications, feed polling, or publishing in an isolated restore environment.
- Do not delete or overwrite the source backup after a test.
- A successful checksum proves byte-level consistency against the recorded checksum; it does not prove that the backup is complete or restorable.
- A successful restore rehearsal does not authorize production cutover.

## Backup manifest

For each backup artifact, record a metadata-only manifest in the approved private location:

| Field | Required record |
|---|---|
| Backup ID | Unique, non-secret identifier |
| Created at | UTC timestamp |
| Source component | Exact application or data component |
| Artifact location | Private storage reference; never a public credential-bearing URL |
| Artifact size | Bytes |
| SHA-256 | Digest calculated after upload and rechecked before restore |
| Format/version | Archive or database format and relevant version |
| Encryption | Encryption method and key custody reference (never the key) |
| Retention expiry | Approved retention date |
| Operator | Accountable human operator |
| Verification status | PASS / FAIL / NOT TESTED |

Do not place secret values or personal data in this manifest.

## Integrity check

1. Identify the exact artifact using its Backup ID.
2. Confirm that the storage object exists and its size matches the manifest.
3. Calculate SHA-256 locally in the trusted environment.
4. Compare the calculated digest with the independently recorded manifest digest.
5. Record the timestamp, tool/version, result, and operator.
6. If the digest differs, stop. Preserve the artifact and investigate; do not attempt a production restore.

Example commands (run locally against a file you are authorized to access):

```sh
sha256sum /secure/path/backup-artifact
```

On macOS:

```sh
shasum -a 256 /secure/path/backup-artifact
```

Never upload a sensitive backup to an online checksum service.

## Isolated restore rehearsal

1. Obtain explicit authorization for the rehearsal and identify the target environment.
2. Create a disposable, isolated environment with outbound publishing, schedulers, webhooks, and notifications disabled.
3. Verify the backup checksum before extraction or import.
4. Scan and inspect the archive contents before extraction; reject unexpected paths, executable payloads, or files outside the expected backup scope.
5. Restore only into the isolated environment using the documented application/database version.
6. Keep production credentials out of the rehearsal environment. Use synthetic credentials and synthetic test records.
7. Run read-only integrity checks: schema/version compatibility, expected table or file presence, record-count ranges where safe, and application startup/health checks.
8. Confirm that no scheduled job or external side effect ran.
9. Record failures and limitations. Destroy the disposable environment after evidence has been retained, without deleting the original backup.

If the actual backup format or restore command is unknown, mark the restore step **BLOCKED — RESTORE PROCEDURE NOT DOCUMENTED**. Do not guess commands against production.

## Recovery decision record

A human operator must complete this record before any production recovery:

- Incident / change reference:
- Backup ID and UTC creation time:
- Source and target components:
- Integrity result:
- Restore rehearsal result and evidence:
- Known data-loss window (RPO):
- Expected recovery duration (RTO):
- Credential rotation plan:
- Duplicate-publication prevention plan:
- Rollback / abort condition:
- Approving Owner / operator:
- Final decision: GO / NO-GO

Production recovery, credential rotation, DNS changes, and publishing resumption remain separate controlled actions requiring their own authorization.

## Evidence and status labels

Use only evidence-backed labels:

- **PASS** — the named check ran and its output was inspected.
- **FAIL** — the named check ran and failed.
- **NOT TESTED** — the check was not run.
- **NOT VERIFIED** — evidence is missing or inconclusive.
- **BLOCKED** — a specific prerequisite prevents the check.

Never mark a backup or restore as PASS merely because an artifact exists.

## Current repository evidence

- This document is a procedure, not evidence that backups are currently being created.
- Backup schedule, storage provider, encryption configuration, retention policy, restore commands, RPO, and RTO: **NOT VERIFIED**.
- A real integrity check and isolated restore rehearsal: **NOT TESTED**.
- No production data, credentials, bot runtime, scheduler, or publishing configuration was changed by this documentation task.
