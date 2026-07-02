# Pattern 3 · Working-memory metabolism: budget, then graduate or cremate

> **中文摘要**：只进不出的工作记忆会退化成 changelog，每次开会话先交注意力税。治法三件：① **密度预算**——焦点段总行数设闸（闸设在行数不设在条数：读者是 AI，约束是注意力稀释，按 token 计价；3 条 500 字巨条目比 10 条精瘦条目毒）；② **条目契约**——每条 ≤15 行 = 状态 + 结论 + 指针，叙事外置到决策记录（写入端薄，排出才永远便宜）；③ **离场只有两种**——毕业（升入长保质期载体）或火化（删，changelog 兜底）。排出由对账器产"毕业/火化"菜单，人批菜单式一次拍板；数字锚取"上一次已知健康态"，是可调默认不是定理。

## Problem

A cross-session working-memory file has a natural failure mode: it only
grows. Each session appends its focus; nothing ever leaves. Within months the
file is a compressed changelog wearing a "working memory" name tag, and every
new session pays an attention tax parsing stale threads before doing any work.

The subtle part: the file usually *had* a content boundary ("only meta-state,
no project detail") that held. What it never had is a **density boundary**.

## The three mechanisms

### 1. A budget on lines, not entry count

Declare a hard size for the focus section (e.g. 100 lines, alert at 150) in
the file's own header, and reconcile it with a script
(`tools/metabolism_check.py`) on a recurring pulse.

Why lines and not "7±2 entries": the reader is an agent, and an agent's
constraint is attention dilution priced in tokens — three 500-word entries
poison the context worse than ten lean ones. A count cap doesn't stop the
actual pathology; a size cap does.

Where the number comes from: not derivation — anchor it to the last known
healthy state of the file (the size it was after your last deliberate
rewrite), then adjust by measurement. It is a tunable default, not a theorem.

### 2. An entry contract at write time

Each focus entry ≤ ~15 lines: one status line, a few conclusions, pointers to
the durable records (decision docs, changelog). Narrative, emergent ideas and
process detail do not enter this file — they live in the decision record the
entry points to.

This is the load-bearing half: eviction is only ever cheap if the durable
content was externalized *at write time*. An entry that is pure cache can be
deleted with zero loss; an entry that smuggled in narrative cannot.

### 3. Only two exits: graduate or cremate

- **Graduate** — the content is still being referenced; promote it to a
  long-lived home (spec, rules, knowledge base) and delete the entry. Content
  that "keeps being useful" was never working-memory material; its residence
  here is a signal it hasn't found its real home yet.
- **Cremate** — the thread is done; delete the entry. The changelog already
  holds the full story.

The reconciler produces the two-column eviction menu; the human resolves it
in one batch pass. The agent proposes, the human decides — the script never
deletes anything itself.

A useful side effect: recurring "pending decision" lines masquerading as
memory entries are actually a *queue*. Give them their own structured
section (one line per item, delete when decided) instead of letting them
squat among focus entries.

## One-line framing

**The file is a waiting room, not an archive.** Everything in it is en route
to a long-lived home or to deletion; the only illegal state is permanent
residence.

Run it: `python tools/metabolism_check.py examples/working-memory.sample.md --today 2026-07-02`
(the sample's section is titled "Current focus", the script's default; use `--section` for other titles)
