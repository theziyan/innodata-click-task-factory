# Verified baseline

- Repository: `pallets/click`
- Commit: `08b803cf32ceb2ae6a772c62d5da42757a897d44`
- Result: **2,543 passed, 109 skipped, 1 xfailed**
- Python: 3.14 in the Codex workspace
- Test invocation put the checked-out `src` directory first on the import path so the test suite exercised the pinned source, not another installed Click version.

The complete test command finished successfully. To repeat this check on a clone, install pytest, then run `verify-baseline.ps1` with the repository path.

