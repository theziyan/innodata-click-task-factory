"""Validate and bundle the Click task-factory artifacts."""

from __future__ import annotations

import argparse
import json
import subprocess
import tomllib
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
REQUIRED = (
    "instruction.md",
    "task.toml",
    "environment/Dockerfile",
    "solution/patch.diff",
    "tests/test_outputs.py",
    "tests/test.sh",
    "tests/fail_to_pass.json",
    "tests/pass_to_pass.json",
)


def git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def validate(repo: Path) -> dict:
    catalog = json.loads((ROOT / "task_candidates.json").read_text(encoding="utf-8"))
    expected = catalog["base_commit"]
    actual = git(repo, "rev-parse", "HEAD")
    if actual != expected:
        raise ValueError(f"Repository is at {actual}, expected pinned baseline {expected}")

    results = []
    for spec in catalog["tasks"]:
        task_id = spec["id"]
        folder = ROOT / "tasks" / task_id
        missing = [name for name in REQUIRED if not (folder / name).is_file()]
        if missing:
            raise ValueError(f"{task_id}: missing required files: {', '.join(missing)}")

        metadata = tomllib.loads((folder / "task.toml").read_text(encoding="utf-8"))["metadata"]
        if metadata.get("base_commit") != expected:
            raise ValueError(f"{task_id}: task.toml baseline does not match the catalog")
        if metadata.get("repository") != catalog["repository"]:
            raise ValueError(f"{task_id}: repository does not match the catalog")

        for name in ("fail_to_pass", "pass_to_pass"):
            cases = json.loads((folder / "tests" / f"{name}.json").read_text(encoding="utf-8"))
            if not isinstance(cases, list) or not cases or not all(isinstance(x, str) for x in cases):
                raise ValueError(f"{task_id}: {name}.json must be a non-empty list of test IDs")

        patch = folder / "solution" / "patch.diff"
        subprocess.run(
            ["git", "-C", str(repo), "apply", "--check", str(patch)],
            check=True,
            capture_output=True,
            text=True,
        )
        results.append({"task": task_id, "status": "package and baseline patch checks passed"})
    return {"repository": catalog["repository"], "base_commit": expected, "tasks": results}


def bundle(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or path == destination or "__pycache__" in path.parts:
                continue
            if path.suffix.lower() == ".zip":
                continue
            archive.write(path, path.relative_to(ROOT))


def main() -> None:
    parser = argparse.ArgumentParser(description="Check and bundle the Innodata Click task packages.")
    parser.add_argument(
        "--repo",
        type=Path,
        default=ROOT.parents[1] / "work" / "click",
        help="local Click clone checked out at the pinned baseline commit",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "innodata-click-starter.zip",
        help="zip path to create after package checks pass",
    )
    args = parser.parse_args()

    report = validate(args.repo.resolve())
    report_path = ROOT / "factory-check.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    bundle(args.output.resolve())
    print(f"Checked {len(report['tasks'])} task packages against {report['base_commit']}.")
    print(f"Validation checklist saved to {report_path}")
    print(f"Bundle created at {args.output.resolve()}")
    print("Note: run Harbor nop/oracle checks separately; this script does not claim container validation.")


if __name__ == "__main__":
    main()
