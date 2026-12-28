# task-ledger-template

![Method: AI-Driven](https://img.shields.io/badge/Method-AI--Driven-blue)
![Platform: GitHub Projects](https://img.shields.io/badge/Platform-GitHub%20Projects-24292f)
![Patrol: 30 min](https://img.shields.io/badge/Patrol-30%20min-green)
![Dispatch: Agent-Agnostic](https://img.shields.io/badge/Dispatch-Agent--Agnostic-orange)
![Network: Muse Network](https://img.shields.io/badge/Network-Muse%20Network-purple)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow)
![Last Commit](https://img.shields.io/github/last-commit/Xenuzever/task-ledger-template)

[日本語版はこちら](README_ja.md) — auto-generated from this README on every push.

A public template for AI-driven task management.

An AI agent runs a periodic patrol to advance tasks, while the human focuses on decisions and approvals. The orchestrator agent (e.g. Muse) manages the ledger, and worker agents (Claude Code, Codex, and others) are dispatched in parallel through an agent-agnostic instruction format.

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
