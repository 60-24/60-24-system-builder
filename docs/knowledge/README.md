# System Builder — Project Knowledge

**Status:** initial baseline v0.1. Scope: System Builder as an independent project-building foundation, not the P2P runtime.

## Start here
1. [README](../../README.md) — current capability and safety boundary.
2. [Work protocol](WORK_PROTOCOL.md).
3. [Lessons learned](LESSONS_LEARNED.md).
4. [Knowledge ontology](ONTOLOGY.md).
5. [Agent instructions](../../AGENTS.md).

## Current factual boundary
The current README describes a minimal deterministic Python foundation: validate JSON intent, generate a deterministic plan, write only new files below the selected output directory and emit a SHA-256 manifest. It explicitly does not execute generated code, invoke shell commands, access the network, deploy software, integrate an LLM/agent or modify its own source.

Do not describe planned orchestration, graph storage, autonomous execution or production readiness as implemented unless code and tests prove it.

## Knowledge authority
Code/tests define implementation behavior. README defines the current user-facing boundary. Approved decisions/contracts define accepted direction. Issues, PRs, CI and session notes provide scoped work/evidence. Chat is context, not canonical project state.

> **Maksymalizacja przez minimalizację. Małe kroki. Małe kontrakty.**

Build the smallest deterministic, testable increment. Preserve human approval for changes to safety boundaries and authority.