# Pattern 1 · One fact per file, description as the recall trigger

> **中文摘要**：一条记忆一个文件；frontmatter 的 `description` 不是简介，是**召回触发器**——必须写"什么场景该读我 + 一行核心结论"；`MEMORY.md` 索引只装指针每会话注入，记忆本体按需加载。类型四分：`user`（用户是谁）/ `feedback`（被纠正过的做法，必须带 Why）/ `project`（进行中事务的线头）/ `reference`（外部资源指针）。

## Problem

Agent memory tends to be written for storage and read for nothing. A memory
that no future session ever loads is dead weight; a memory that loads every
session is an attention tax. The failure is almost never in the fact itself —
it is in the *retrieval contract*.

## Rules

1. **One fact per file.** A file is the unit of recall, update, and deletion.
   Merging facts means you can never retire one without re-editing the others.

2. **`description` is a recall trigger, not a summary.** It must answer two
   questions in one line: *when should a future session read me* (trigger
   phrases, task shapes) and *what is the one-line conclusion*. The agent
   decides whether to load the body from this line alone — write it for that
   decision.

   ```yaml
   description: read BEFORE installing any Python dependency; user corrected
     pip usage twice; uv is the standard, pip breaks the lockfile
   ```

3. **Index and body are different tiers.** `MEMORY.md` holds one pointer line
   per memory and is injected every session; bodies load on demand. Never put
   memory content in the index — that converts a lookup table into a tax.

4. **Four types, one axis: where the fact comes from and how it is used.**
   - `user` — who the user is (role, expertise, preferences)
   - `feedback` — corrected behavior; must carry **Why** and **How to apply**,
     or the correction gets re-litigated in three weeks
   - `project` — thread state of ongoing work; convert relative dates to absolute
   - `reference` — pointers to external resources, never the secrets themselves

5. **Don't store what the repo already records.** Code structure, past fixes
   and git history are derivable; storing them creates a second source of
   truth that will drift. Store what is *not* derivable: preferences,
   corrections, decisions, and the reasons behind them.

## Why this works

The scarce resource is not storage, it is the next session's attention. Every
rule above pushes cost from "always paid" (index bloat, dead facts) to "paid
when relevant" (on-demand bodies keyed by honest triggers).

See `examples/memory/` for a working set.
