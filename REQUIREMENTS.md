# Track 1 requirements captured from the participant guide

## Repository and baseline

- Use exactly one approved repository. This starter uses `pallets/click`.
- Select a stable commit, prove the existing suite passes there, and record the full 40-character SHA in every task's `task.toml` as `base_commit`.
- Generated features must not already exist upstream of that baseline.
- Each task must run with the repository's language, dependencies, and test runner.

## Factory output

- Produce five tasks from the one repository.
- Tasks must differ in behavior, rules, or interactions. Rewording the same change does not count.
- Use Harbor `0.25.x` task format.
- Expected package components from the guide:
  - `instruction.md` — the full task requirements shown to the evaluated coding agent.
  - `solution/` — reference implementation as a code patch.
  - `tests/` — new feature tests, regression checks and test runner; include `fail_to_pass.json` and `pass_to_pass.json`.
  - `environment/Dockerfile` — builds the selected repository at `base_commit`.
  - `task.toml` — metadata including repository, full baseline commit and license.

## Validation matrix

For every package, run both checks in isolated containers and retain their logs:

| Check | Expected result | What it proves |
|---|---:|---|
| `nop` | reward `0.0` | The unmodified repository fails the new feature tests while existing regression checks pass. |
| `oracle` | reward `1.0` | Applying the reference patch makes all feature and regression tests pass. |

The guide strongly recommends mutation testing to show the feature tests detect deliberately broken implementations.

## Final submission contents

- Runnable source code and setup/run instructions.
- Sample task packages tied to the baseline commit.
- Validation evidence: logs, execution metrics, failure cases and documented manual corrections.
- Technical explanation of design, assumptions, reused components, models and variation strategy.
- A walkthrough video demonstrating the factory end to end.

## Scope and security

The guide disallows malicious code, tests that exploit vulnerabilities, tests requiring external network access, and real credentials. Any coding agents or models used for Track 1 must be declared in the technical explanation. Keep keys in environment variables and out of the repository.

