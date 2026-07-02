# Pattern 4 · Cross-harness bridge: one source of truth, per-harness mirrors

> **中文摘要**：同一个人常用两套以上 AI 工具（如 Claude Code + Cursor），每套的记忆机制互不相通，跨工具就"失忆"。治法不是双写（必然漂移），是**单真相源 + 镜像索引**：记忆本体只住一套 harness；另一套放一张常驻索引表（触发场景 → 该 Read 哪个记忆文件 → 一行结论），命中场景时按需把对方的记忆文件读进上下文。索引零拷贝、真相源单点、增量维护只改一行。配套：Stop 钩子把记忆目录自动 git 提交推远端（节流 5 分钟、后台异步、永不阻塞会话），记忆变成有历史、可回滚、可迁机的资产。

## Problem

Anyone who works across two AI harnesses (say, Claude Code and Cursor) hits
the same wall: each tool has its own memory mechanism, in its own location,
loaded by its own rules. The naive fixes both fail:

- **Copy the memories into both** → two sources of truth, guaranteed drift.
- **Keep separate memories per tool** → the correction you taught tool A gets
  re-violated by tool B next morning.

## The bridge

Pick one harness as the **single source of truth** for memory bodies. In the
other harness, install a **bridge index** — an always-loaded table with one
row per memory:

| trigger scenario | memory file to read | one-line conclusion |
|---|---|---|
| any Python dependency work | `<memory-root>/feedback_prefer-uv-over-pip.md` | uv only, pip breaks the lockfile |
| task needs staging data | `<memory-root>/reference_staging-db-access.md` | via bastion alias, creds in vault |

Rules:

1. **The bridge holds pointers, never bodies.** On a scenario hit, the agent
   reads the target file across the filesystem boundary. Zero copies exist.
2. **The one-line conclusion column is a degraded-mode answer** — enough to
   act safely even if the agent skips the full read, and cheap enough to keep
   loaded always.
3. **Maintenance is one row per memory.** New memory → add a row. Retired
   memory → delete the row. The bodies never move.
4. **Scope what belongs to which side explicitly.** Personal profile facts,
   employer-specific rules and project state may have different homes; the
   bridge should say where each *isn't*, or agents will write duplicates.

## Persistence: memory as a versioned asset

File-based memory has a second weakness: it lives in a dot-directory on one
machine, unversioned. Pair the bridge with an auto-sync hook
(`tools/auto-push-memory.ps1`, PowerShell; the pattern ports trivially):

- fires on the harness's session-end (Stop) hook
- copies the user-level instructions file, every project's `memory/`
  directory, and the hook scripts themselves into a local staging git repo
- commits and pushes **in a detached background process** — the hook returns
  immediately and never blocks or errors the session
- throttled (once per 5 minutes) so rapid consecutive sessions don't spam
  commits; every failure path logs and exits 0

Memory becomes what it should have been all along: an asset with history,
rollback, and machine portability.
