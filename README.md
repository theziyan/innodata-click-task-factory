## Demo video

[Watch our project demo on Vimeo](https://vimeo.com/1252905144?fl=ip&fe=ec)
# Innodata AI Hackathon — Click task packages

This folder contains a reusable, human-in-the-loop task-packaging workflow and five draft Harbor task packages for Track 1, all pinned to the same Click baseline.

## Completed so far

- Repository: `pallets/click`
- Baseline commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`
- Baseline suite: **2,543 passed, 109 skipped, 1 xfailed**
- Five packages include a task brief, `task.toml`, Dockerfile, feature tests, regression test IDs, test runner, and reference patch.
- The local reference checks passed for all five packages: choice normalization (2), path expansion (2), group aliases (3), custom environment splitting (2), and echo flush control (4).
- `factory.py` checks that all five packages match the catalog and baseline, verifies the reference patches apply, and rebuilds the shareable zip.
- `FACTORY_METHOD.md` explains how the same workflow can be reused for new feature tasks.

## Before submitting

These are **prepared drafts, not a verified final submission**. Harbor `0.25.x` and Docker are not available in the current environment, so the official isolated-container checks have not been run. The folder now includes a reusable packaging/checking script, but that script does not replace Harbor validation or organizer review. Before uploading, run each package using the organizer's exact task interface and confirm:

1. `harbor run -p <task_dir> -a nop -k 1 -o <out_dir> --no-delete -y` gives reward `0.0`.
2. `harbor run -p <task_dir> -a oracle -k 1 -o <out_dir> --no-delete -y` gives reward `1.0`.
3. The packages satisfy the detailed report and the submission form accepts the deliverables.

Do not describe Harbor validation as complete until those runs succeed. Save their logs and include them with the submission materials.

## Packages

| Folder | Feature |
|---|---|
| `tasks/choice-normalizer` | Normalize `Choice` values with a caller-provided function. |
| `tasks/path-expand-user` | Optionally expand `~` in `Path` values before validation. |
| `tasks/group-command-aliases` | Register alternate command names while preserving canonical help output. |
| `tasks/option-envvar-splitter` | Let an option define how its environment-variable value is split. |
| `tasks/echo-flush-control` | Add explicit flush control to `echo` and `secho`. |

## Evidence and planning

- `BASELINE.md` records the baseline run.
- `REQUIREMENTS.md` captures the organizer requirements collected so far.
- `task_candidates.json` records the feature ideas and metadata.
- `factory.py` validates the package set and refreshes the zip.
- `FACTORY_METHOD.md` documents the reusable human-in-the-loop workflow.
- `verify-baseline.ps1` documents how to reproduce the baseline suite.

The final event submission still needs a concise technical explanation, the organizer-requested demo video, and the Harbor run logs. Follow the current event page for the exact upload form and closing time.
