[日本語](README_ja.md)

# task-ledger-template

![Method: AI-Driven](https://img.shields.io/badge/Method-AI--Driven-blue)
![Platform: GitHub Projects](https://img.shields.io/badge/Platform-GitHub%20Projects-24292f)
![Patrol: 30 min](https://img.shields.io/badge/Patrol-30%20min-green)
![Dispatch: Agent-Agnostic](https://img.shields.io/badge/Dispatch-Agent--Agnostic-orange)
![Network: Muse Network](https://img.shields.io/badge/Network-Muse%20Network-purple)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow)
![Last Commit](https://img.shields.io/github/last-commit/Xenuzever/task-ledger-template)

A public template for AI-driven task management.

An AI agent runs a periodic patrol to advance tasks, while the human focuses on decisions and approvals. The orchestrator agent (e.g. Muse) manages the ledger, and worker agents (Claude Code, Codex, and others) are dispatched in parallel through an agent-agnostic instruction format.

## Quick facts — can I use this?

| | |
|---|---|
| What it is | A method + template for running tasks with an AI agent: a patrol-checked ledger on GitHub, one project per initiative, evidence-based completion |
| Requirements | A GitHub account, the `gh` CLI (with the `project` scope), and one AI agent to act as orchestrator (e.g. Muse). Worker agents (Claude Code, Codex, …) are optional |
| Cost | Free. Built on GitHub's free tier and free, offline tooling only |
| License | MIT |
| Status | Template v0.1 — in active use by the author, being refined in the open |

## Architecture (C4 model)

### Level 1 — System Context

![C4 System Context](docs/images/c4-context.png)

### Level 2 — Containers

![C4 Containers](docs/images/c4-container.png)

## Why

- **Nothing falls through the cracks.** Every task lives in the ledger and is swept by the patrol — nothing exists only in a chat thread.
- **You stop asking "what's the status?"** One entrance shows every initiative and where it stands.
- **Humans only decide.** The agent advances everything else and raises only decisions, in a Yes/No format with a recommendation.
- **No double bookkeeping.** Each fact lives in exactly one place: the ledger says what to check, each project says how far it has come.
- **Done means verified.** Completion is judged by evidence (commits, tests, production checks), never by self-report.
- **It survives a change of agent.** The structure lives in GitHub, not in one agent's memory, so another agent — or a person — can take over.
- **It runs on free tiers.** GitHub plus free, offline tooling; no new paid services.

## Contents

| File | Description |
|---|---|
| `DESIGN.md` | The full design: overview, role split, patterns with and without a code repository, state transitions, operating rules, placement rules, and collaboration with other people's agents (Muse Network) |
| `templates/task-ledger.md` | The task ledger template (type, cadence, parallel group, status, next step, detail link) |
| `skill/SKILL.md` | A skill that builds this structure on GitHub (steps, dispatch format, adapters, parallelism rules) |
| `AGENTS.md` | Entry point and working rules for any agent operating in this repository |
| `LICENSE` | MIT License |

## How to use

1. Read `DESIGN.md` to understand the method.
2. Give `skill/SKILL.md` to your agent and have it build the structure under your account / organization.
3. Operate by having the patrol read the ledger repository and reflect progress into per-initiative projects.

## Principles

- The ledger holds *what to check*; each project holds *how far it has come*. Never write the same fact in two places.
- Statuses are only four: Not started / In progress / Awaiting review / Done.
- Completion is judged by evidence (commits, test results, production checks), not by self-report.
- Irreversible actions are never taken without the human's confirmation.
