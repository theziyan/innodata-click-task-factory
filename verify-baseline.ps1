param(
    [Parameter(Mandatory = $true)]
    [string] $RepoPath
)

$ErrorActionPreference = 'Stop'
$expectedCommit = '08b803cf32ceb2ae6a772c62d5da42757a897d44'
$actualCommit = (git -C $RepoPath rev-parse HEAD).Trim()

if ($actualCommit -ne $expectedCommit) {
    throw "Expected Click commit $expectedCommit, found $actualCommit."
}

$oldPythonPath = $env:PYTHONPATH
try {
    $env:PYTHONPATH = Join-Path $RepoPath 'src'
    Push-Location $RepoPath
    python -m pytest -q
    if ($LASTEXITCODE -ne 0) {
        throw "Click baseline tests failed with exit code $LASTEXITCODE."
    }
}
finally {
    Pop-Location
    $env:PYTHONPATH = $oldPythonPath
}

