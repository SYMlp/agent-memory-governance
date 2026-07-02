# agent-memory-governance

Governance patterns for file-based agent memory — the part that keeps a
Markdown memory system *trustworthy* after month one.

Four patterns, one runnable reconciler, one persistence hook. Extracted from a
personal knowledge system that has run daily since early 2026 across two AI
harnesses (Claude Code and Cursor), where every mechanism here was grown in
response to an actual failure, not designed in advance.

**中文说明在下半部分。**

## The problem

Markdown-file memory for AI agents is easy to start: write facts to files,
load them next session. Every such system then meets the same four failures:

| failure | symptom | pattern |
|---|---|---|
| memory written for storage, not recall | facts exist but never load at the right moment | [1 · file format](patterns/01-memory-file-format.md) |
| agent-generated claims silently become "facts" | you can't tell what the human actually stands behind | [2 · trust gating](patterns/02-trust-gating.md) |
| working memory only grows | every session pays an attention tax on stale threads | [3 · metabolism](patterns/03-working-memory-metabolism.md) |
| each AI tool has its own memory | corrections taught to tool A get re-violated by tool B | [4 · cross-harness bridge](patterns/04-cross-harness-bridge.md) |

The through-line: **the scarce resource is the next session's attention, and
the human's trust is a gated resource, not a default.** Storage is free;
attention and trust are not.

## What's here

- **[patterns/](patterns/)** — the four patterns. Each: problem → rules →
  why it works. Each opens with a one-paragraph Chinese summary.
- **[tools/metabolism_check.py](tools/metabolism_check.py)** — stdlib-only
  reconciler for pattern 3: checks a working-memory file against its declared
  density budget, flags oversized and stale entries, and emits a
  graduate-or-cremate eviction menu (graduate = promote the content to a
  long-lived home; cremate = delete it, the changelog keeps the story).
  Reports only — it never edits; the deletion decision stays with the human.
  CI-friendly exit codes.
- **[tools/auto-push-memory.ps1](tools/auto-push-memory.ps1)** — session-end
  hook that mirrors the memory directories into a local git repo and pushes in
  a detached background process. Memory becomes a versioned, portable asset.
- **[examples/](examples/)** — a working-memory file with its density
  boundary declared in-file (one entry deliberately violates the contract, so
  the reconciler has something to catch), and a small memory set with
  status/origin fields and a pointer-only index.

Try it (one line, works in bash and PowerShell):

```
python tools/metabolism_check.py examples/working-memory.sample.md --today 2026-07-02
```

Expected: budget OK, one entry flagged `oversize, stale 51d`, and a two-option
eviction menu.

## Design positions (the opinionated part)

1. **Existence ≠ usable.** An agent may write anything; only human
   confirmation makes it citable. Silence is not confirmation.
2. **Feels-understood ≠ understood.** Imported knowledge upgrades to "owned"
   only through verification (answer *and explain*), never by declaration.
3. **Budgets go on size, not item count.** The reader is an agent; its
   constraint is attention dilution, priced in tokens.
4. **Working memory is a waiting room, not an archive.** Graduate or cremate;
   permanent residence is the only illegal state.
5. **Reconcilers report, humans decide.** Every declared boundary gets a
   script that checks it on a pulse — and no script deletes anything. A
   boundary without a reconciler will drift; I watched it happen.

---

# 中文说明

**这是什么**：基于 Markdown 文件的 agent 记忆系统，起步容易——写文件、下次会话加载。难的是三个月后它还值得信。这个仓收录 4 个治理模式 + 1 个可跑的对账器 + 1 个持久化钩子，全部提取自一套 2026 年初以来每天真实运行、横跨 Claude Code 和 Cursor 两套工具的个人知识系统——每个机制都是踩过真实失败后长出来的，不是事先设计的。

**四个失败模式与对策**：

1. **记忆写了但召回不了** → 一条记忆一个文件，`description` 写成召回触发器（什么场景读我 + 一行结论），索引只装指针（[模式 1](patterns/01-memory-file-format.md)）
2. **AI 写的东西悄悄变成"事实"** → status × origin 双轴守门：存在≠可用（人确认才可引用）、以为懂≠真懂（测验通过才算掌握）（[模式 2](patterns/02-trust-gating.md)）
3. **工作记忆只进不出** → 密度预算（闸设行数不设条数）+ 条目契约（≤15 行，叙事外置）+ 离场二选一（毕业进长效载体 / 火化删除，changelog 兜底）（[模式 3](patterns/03-working-memory-metabolism.md)）
4. **跨工具失忆** → 单真相源 + 镜像索引表，零拷贝；配 Stop 钩子自动 git 版本化（[模式 4](patterns/04-cross-harness-bridge.md)）

**一条贯穿的立场**：稀缺的不是存储，是下一次会话的注意力和人的信任。所有声明的边界都要挂对账脚本按节律检查——没挂对账器的声明一定漂移（这是实测结论不是猜想）；而对账器只报告，删改永远由人拍板。

MIT License.
