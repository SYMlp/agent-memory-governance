---
name: prefer-uv-over-pip
description: read BEFORE installing any Python dependency; user corrected pip usage twice (2026-05-14, 2026-06-02); uv is the project standard, pip breaks the lockfile
metadata:
  type: feedback
  status: confirmed
  origin: experiential
---

Use `uv add` / `uv sync`, never bare `pip install`, in this user's projects.

**Why**: the team locks dependencies with `uv.lock`; a stray `pip install`
creates environment drift that surfaces days later as "works on my machine".
The user corrected this twice — second time explicitly: "please stop using pip here".

**How to apply**: before any dependency change, check for `uv.lock` in the repo
root. Present: use uv commands. Absent: ask which tool manages the environment.
