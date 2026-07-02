---
name: staging-db-access
description: read when a task needs staging data; connection must go through the bastion alias `stg-bastion`, never a direct host; credentials live in the team vault, never in chat
metadata:
  type: reference
  status: confirmed
  origin: sourced
---

Staging database is reached via the bastion alias `stg-bastion` (configured in
`~/.ssh/config`), then `psql -h localhost -p 5433`. Direct connections to the
DB host are firewalled and will hang, not fail — a common time sink.

Credentials: team vault, path `infra/staging/postgres`. Never paste secrets
into the conversation; reference the vault path instead.
