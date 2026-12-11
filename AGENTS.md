# System Builder — Contributor and AI Agent Instructions

## Source of Truth
This repository is authoritative for the current System Builder implementation. Read README.md and docs/knowledge/README.md before work. Conversation memory is context, not project state.

## Project boundary
System Builder is the system-building foundation. A target system such as P2P 60-24 is a separate project. Do not mix their repositories, domain ontology, release status or implementation claims.

## Current safety boundary
The current bootstrap does not execute generated code, invoke shell commands, access the network, deploy software, integrate LLM/agents or modify its own source. Do not weaken these boundaries without explicit human approval and a dedicated safety contract.

## Required workflow
1. Confirm repository, branch, base commit SHA and task ID.
2. Read README.md, docs/knowledge/WORK_PROTOCOL.md and relevant code/tests/decisions.
3. Inspect existing schemas, examples, tests and issues before adding new abstractions.
4. Classify work as REAL_GAP / FEATURE / TODO / OPINION / DUPLICATE / UNKNOWN.
5. Define one observable goal, owner, allowed/forbidden paths, acceptance and stop conditions.
6. Implement the smallest coherent change.
7. Add/update tests; for defects, prove RED for the intended reason before implementation.
8. Run tests and record exact commands, environment and outcomes.
9. Report changed paths, commit/PR, evidence, limitations, risks and next owner.
10. Update lessons only when reusable learning is supported by evidence.

## Small contracts
Every non-trivial task uses the work-packet template in docs/knowledge/WORK_PROTOCOL.md. One task has one accountable owner. Parallel work requires disjoint files/contracts and shared vocabulary/evidence.

## Authority and safety
- Bounded documentation, tests and changes within approved contracts may proceed.
- Changes to input/output contracts or generated-file semantics require human review.
- Introducing code execution, shell/network access, deployment, credentials, agent autonomy or permission expansion requires explicit human approval.
- Unclear destructive behavior, path escape, overwrite or permission scope means STOP.
- Never merge, push to main, rewrite history or change workflows without explicit human authorization. Use a task branch and PR.

## Evidence
A local test is not CI. A unit test is not production proof. VERIFIED requires evidence against acceptance criteria. OPEN is not DONE. Never claim PASS/GREEN without the tested commit and actual result.

## Principle
Maksymalizacja przez minimalizację. Małe kroki. Małe kontrakty. If no real GAP exists, report NO GAP and stop.
