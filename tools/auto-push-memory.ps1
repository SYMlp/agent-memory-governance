# Stop hook: auto-sync agent memory to a git repo after every chat session.
#
# Trigger : hooks.Stop in the harness settings (fires once per session end)
# Scope   : user-level CLAUDE.md / projects/<*>/memory/ / hooks/*.py
# Output  : commit + background `git push origin main` in a local staging repo
# Failure : logged to $HOME/.claude/auto-push-memory.log; the hook always
#           exits 0 and never blocks or errors the session
#
# Throttle: runs at most once per 5 minutes (rapid consecutive sessions
#           don't spam commits)
#
# Setup   : create the staging repo once —
#             git init $HOME/claude-memory-staging
#             git -C $HOME/claude-memory-staging remote add origin <your-remote-url>
#           The remote URL is read from the staging repo's .git/config,
#           never hardcoded here.

$ErrorActionPreference = "Continue"
$LogFile = "$HOME\.claude\auto-push-memory.log"
$Staging = "$HOME\claude-memory-staging"
$Claude  = "$HOME\.claude"

function Log($msg) { "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] $msg" | Add-Content $LogFile }

# 1) staging repo not initialized -> silently skip (zero intrusion until set up)
if (-not (Test-Path "$Staging/.git")) {
    Log "SKIP: staging not initialized at $Staging"
    exit 0
}

# 2) throttle: at most once per 5 minutes
#    (.last-run lives inside .git/ so it never gets committed by `git add .`)
$LastRun = "$Staging\.git\last-run"
if (Test-Path $LastRun) {
    $diff = (Get-Date) - (Get-Item $LastRun).LastWriteTime
    if ($diff.TotalMinutes -lt 5) { exit 0 }
}

try {
    # 3) sync user-level instructions file
    if (Test-Path "$Claude\CLAUDE.md") {
        New-Item -ItemType Directory -Path "$Staging\user" -Force | Out-Null
        Copy-Item "$Claude\CLAUDE.md" "$Staging\user\CLAUDE.md" -Force
    }

    # 4) sync every project's memory/ subdirectory (memory only — no sessions,
    #    no tool results). robocopy /MIR mirrors deletions too, keeping the
    #    staging copy identical to the source.
    Get-ChildItem "$Claude\projects" -Directory -EA SilentlyContinue | ForEach-Object {
        $srcMem = "$($_.FullName)\memory"
        if (Test-Path $srcMem) {
            $dstMem = "$Staging\projects\$($_.Name)\memory"
            New-Item -ItemType Directory -Path $dstMem -Force | Out-Null
            robocopy $srcMem $dstMem /MIR /NJH /NJS /NFL /NDL /NP | Out-Null
        }
    }

    # 5) sync hook scripts themselves (no logs/, no __pycache__/)
    New-Item -ItemType Directory -Path "$Staging\hooks" -Force | Out-Null
    Copy-Item "$Claude\hooks\*.py"      "$Staging\hooks\"     -Force -EA SilentlyContinue
    Copy-Item "$Claude\hooks\README.md" "$Staging\hooks\"     -Force -EA SilentlyContinue
    if (Test-Path "$Claude\hooks\lib") {
        New-Item -ItemType Directory -Path "$Staging\hooks\lib" -Force | Out-Null
        Copy-Item "$Claude\hooks\lib\*.py" "$Staging\hooks\lib\" -Force -EA SilentlyContinue
    }

    # 6) anything actually changed?
    Push-Location $Staging
    try {
        $status = git status --porcelain 2>&1
        if (-not $status) {
            New-Item -ItemType File -Path $LastRun -Force | Out-Null
            exit 0  # nothing to commit
        }

        # 7) commit, then push from a detached background process so the hook
        #    returns immediately.
        #    Note: if your remote is on the local network / self-hosted and a
        #    machine-wide HTTP proxy intercepts it, prepend
        #    -c http.proxy='' -c https.proxy='' to the push command below.
        git add . 2>&1 | Out-Null
        $msg = "auto: memory sync $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
        git commit -m $msg -q 2>&1 | Out-Null

        $pushScript = "Set-Location '$Staging'; git push origin main 2>&1 | Out-File '$LogFile' -Append"
        Start-Process -FilePath "pwsh" `
            -ArgumentList "-NoProfile", "-WindowStyle", "Hidden", "-Command", $pushScript `
            -EA SilentlyContinue | Out-Null

        Log "OK: commit + background push triggered ($msg)"
    } finally {
        Pop-Location
    }

    New-Item -ItemType File -Path $LastRun -Force | Out-Null
}
catch {
    Log "ERR: $_"
    # never throw — the hook must not surface errors at session end
}

exit 0
