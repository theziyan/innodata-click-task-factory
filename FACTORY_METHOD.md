# Reusable task-factory method

## Method

The factory uses a human-in-the-loop, test-first workflow for turning feature opportunities in a maintained repository into runnable coding-agent tasks:

1. Pin one repository and full baseline commit, then run its existing suite.
2. Find a small user-facing behavior gap in a different public API area. Check the pinned source and docs so the requested feature is absent.
3. Record each task as a structured card in `task_candidates.json`: API area, user need, observable behavior, compatibility rules, and test cases.
4. Write a focused requirement, reference patch, feature tests, and regression test IDs for each card.
5. Run the local feature checks, check that every reference patch applies to the unchanged baseline, then bundle the packages consistently.
6. Run Harbor `nop` and `oracle` checks in containers. Keep only packages where the unmodified code fails the new behavior tests and the reference implementation passes all checks.

The human review in steps 2–4 is deliberate: a task must describe a real user need and have a trustworthy implementation and tests. The repeatable automation in `factory.py` checks the baseline, package completeness, metadata consistency, test-list format, and patch applicability, then emits one shareable zip. The five Click packages demonstrate variation across parameter types, groups, environment-variable parsing, and output streams.

## Current validation boundary

The baseline and local reference checks were run. `factory.py` also verifies package structure and patch applicability against the pinned checkout. Harbor and Docker are not installed in the current environment, so container rewards, mutation testing, and the official task-interface check remain pending. This method does not claim those checks were completed.

## Re-run

From this folder, with the Click clone checked out at the pinned SHA:

```powershell
python factory.py --repo ..\..\work\click
```

The command writes `factory-check.json` and refreshes `innodata-click-starter.zip` only after all local package and baseline checks pass. Then run the Harbor commands for each subfolder under `tasks/` and attach their logs to the hackathon submission.
