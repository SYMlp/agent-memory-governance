# Pattern 2 · Trust gating: status × origin, two orthogonal axes

> **中文摘要**：给每条知识挂两根正交轴。**status**（draft → candidate → confirmed）管"可不可用"——核心命题**存在 ≠ 可用**，AI 写进来的东西在人确认前不许被推导引用；沉默不是确认、"先放着"不是确认。**origin**（foundational / experiential / sourced）管"归谁所有"——核心命题**以为懂了 ≠ 真的懂了**，sourced 升 experiential 的唯一合法路径是测验答对且能解释，禁止口头"我懂了"直升。高 draft 数不是积压，是纪律在拒绝伪自信。

## Problem

An agent writes into its memory far faster than a human can vet. Without a
gate, every generated claim silently becomes tomorrow's "established fact",
and the memory's authority decays to zero — you can no longer tell what the
human actually stands behind.

There are two distinct trust questions, and collapsing them into one flag is
the usual mistake:

1. **Is this usable?** (has the human confirmed it)
2. **Is this owned?** (does the human actually understand it, or was it merely imported)

## Axis 1 — `status`: existence ≠ usable

| status | meaning | who sets it |
|---|---|---|
| `draft` | agent-generated, unvetted | agent, at write time |
| `candidate` | processed / structured, awaiting human call | agent, after analysis |
| `confirmed` | human explicitly stood behind it | human only |

Rules that give the axis teeth:

- **Every write must carry a status.** No untagged entries.
- **Derivation and synthesis may only cite `confirmed` content.** Citing
  anything weaker must be flagged inline and surfaced to the human.
- **What counts as confirmation is enumerated**, not vibes: an explicit "yes /
  confirmed / proceed". Silence is not confirmation. "Leave it for now" is not
  confirmation.
- A high draft count is not a backlog problem — it is the discipline working,
  refusing to launder unvetted claims into load-bearing facts.

## Axis 2 — `origin`: feels-understood ≠ understood

| origin | meaning |
|---|---|
| `foundational` | discipline-level ground truth (e.g. cognitive-science results), seeded at setup |
| `experiential` | the human has expressed it in their own words, with lived examples |
| `sourced` | imported from papers / docs / other people; material provided, understanding unproven |

The upgrade rule is the whole point:

- **`sourced` → `experiential` is forbidden by declaration.** "I get it now"
  does not upgrade anything, and the agent must not infer understanding.
- **The only legal path is verification**: the human answers a quiz on the
  item *and can explain it*; the agent then proposes the upgrade; the human
  approves; the verification event is logged.
- Downgrade is asymmetric: demonstrated decay lowers a separate *comprehension*
  freshness field (is the understanding still warm, or merely stored), but
  origin itself never downgrades — "once understood" is a historical fact.

## Why two axes and not one

A confirmed-but-sourced fact is usable in derivation yet still flagged as
not-owned — the human knows to double-check before defending it in a meeting.
An experiential-but-draft insight is owned but not yet vetted for reuse. Each
combination carries real information; one flag cannot.

See `examples/memory/` — each sample carries both fields.
