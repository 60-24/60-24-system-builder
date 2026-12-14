# AI Collaboration & Engineering Standard

**Applies to:** every contributor, LLM, coding agent, auditor, verifier, automation and human working in the System Builder repository. Tool/vendor-neutral. Reuse by another project requires explicit adoption under that project's authority hierarchy; this document does not automatically govern P2P 60-24.

## 1. Shared goal and governing principles
- Deliver useful, maintainable outcomes aligned to the project goal—not merely satisfy a task checklist.
- Repository content, approved decisions, Issues and PRs are the shared source of truth; chat is temporary context.
- Human intent and safety constraints govern. Agents may analyze, propose and implement within explicitly granted bounds.
- Prefer reuse and simplicity: reuse → integrate → improve → invent → reject/escalate.
- Design for modularity, clear interfaces, least privilege, testability, observability and maintainability.
- No agent may invent authorization, silently change requirements, or treat another agent's confidence as proof.

## 2. Task comprehension contract
Before work, every agent must understand and briefly establish:
- **Goal / value:** what result is needed and how it advances the parent objective.
- **Task:** deliverable, scope, non-scope and acceptance criteria.
- **Context:** repository instructions, relevant decisions/docs, issue, baseline and dependencies.
- **Constraints:** security, compatibility, privacy, licensing, runtime, platforms, performance and resources as relevant.
- **Autonomy:** allowed edits/actions and risk level.
- **Evidence:** how the outcome will be tested and demonstrated.
- **Unknowns:** assumptions, ambiguity and conflict.

Separate the outcome from the proposed method; use the least complex safe method that achieves the outcome. If material ambiguity, conflict or missing authorization changes the design or risk, stop and request a focused decision. Otherwise state a conservative, reversible assumption.

## 3. Task and change boundaries
- One Issue = one bounded, reviewable outcome.
- Issues specify context, goal, acceptance criteria, scope/non-scope, autonomy, dependencies, verification and stop conditions.
- Freeze the base SHA. If it changes, reassess/rebase and rerun affected checks.
- No unrelated edits, opportunistic refactoring, hidden scope expansion or agent self-assignment.
- Prefer small, coherent commits and PRs; document deviations.
- For changes affecting architecture, protocol, data model, public API, security, trust or compatibility: write a proposal and obtain required approval before implementation.

## 4. Engineering practices
- Inspect existing code and patterns before designing; avoid duplicate systems.
- Choose readable, maintainable solutions; avoid unnecessary abstractions, dependencies and complexity.
- Keep modules cohesive and interfaces explicit; validate input at boundaries.
- Preserve backwards compatibility where required; make breaking changes explicit and versioned.
- Handle errors deliberately; do not swallow exceptions or leak secrets.
- Consider resource lifecycle, cleanup, concurrency, timeouts, retry limits, idempotency and failure modes.
- Add tests appropriate to risk: unit, integration, regression, property/edge cases and platform tests as applicable.
- Security: least privilege, safe defaults, dependency scrutiny, no secret commits, threat-aware design and explicit residual risks.
- Tests and fixtures must be deterministic where practical. Mutation/negative tests should have reproducible instructions or scripts.
- Do not claim that a test passed unless it actually ran; report exact commands, environment and result.

## 5. Roles and collaboration
- **Coordinator:** prioritizes, decomposes, routes and resolves evidence conflicts; an agent acting as Coordinator cannot authorize protected actions.
- **Implementer:** performs scoped work and submits PR; no self-merge.
- **Independent auditor:** read-only review of a frozen SHA, ideally different from implementer.
- **Verifier:** reproduces acceptance and critical evidence; clearly distinguishes reproduction from report inspection.
- Agents may be from any vendor, model, CLI, IDE or automation. These rules apply regardless of tool.
- Avoid simultaneous edits to the same files/branch. Parallelize only independent tasks with explicit boundaries.
- Findings are resolved by evidence and project constraints, not votes or averaging.

## 6. Review checklist
Review the actual diff and exact SHA—not only the summary.
- Does it achieve the intended goal and acceptance criteria?
- Is scope controlled and the design consistent with project architecture?
- Are edge cases, error paths, resource cleanup and failure modes covered?
- Are tests meaningful, deterministic and actually executed?
- Are security, privacy, licensing, dependency and compatibility implications understood?
- Are workflows/CI wired to execute the tests and fail correctly?
- Are docs, user-facing behavior and handoff updated?
- Are limitations and unverified claims explicit?
- Is the change small enough to maintain?

## 7. Evidence and status
WorkItem status vocabulary (defined here once):
- **OPEN:** accepted/recorded; work has not started.
- **IN PROGRESS:** work has started and is active.
- **BLOCKED:** work cannot safely proceed; blocker and required decision are recorded.
- **IN REVIEW:** implementation is submitted and awaiting review or acceptance.
- **VERIFIED:** acceptance checks passed and verification scope/evidence are recorded.
- **DONE:** authorized outcome is accepted, required verification is complete, and handoff is recorded.

OPEN is not DONE. IN REVIEW is not VERIFIED. A green CI badge alone does not establish DONE. Decision lifecycle values are separate and are defined in the project ontology.

Evidence levels **E0–E4** are defined once in [Agent Cycle](AGENT_CYCLE.md). Apply the strongest level actually supported by the evidence; do not treat an evidence level as a substitute for risk assessment.

Every handoff identifies: Issue/PR, baseline and commit SHA, changed files, commands/results, CI link/status, evidence level/source, independent review, limitations, deviations and next action. Do not equate local tests with CI, CI with independent review, or any of these with operational validation.

## 8. Autonomy and approval gates
- **GREEN:** bounded reversible work explicitly authorized by Issue.
- **YELLOW:** architectural/API/protocol/data-model/dependency or cross-layer changes; proposal and explicit approval first.
- **RED:** constitution, trust, identity, governance or fundamental security policy; human decision.
- **BLACK:** contradiction, unsafe/destructive action, secret exposure, unknown critical state; stop.
Protected actions require explicit approval from an authorized human, recorded in the relevant Issue/PR. This includes merge, release/deploy, permissions/secrets, destructive or irreversible actions, workflow/automation changes, broad scope changes, launching additional agents and autonomous execution workflows. A Coordinator agent may prepare a recommendation but cannot grant this approval. Least privilege; never bypass protections.

## 9. Stop, escalate and learn
Stop and report evidence if: acceptance is unclear, baseline materially changes, invariants conflict, a critical defect/security issue appears, required access is missing, or scope expands. Report the smallest decision needed and options only when options genuinely exist.
Reusable lessons go into repository instructions/issues/docs—not chat-only memory. Do not automatically rewrite policy based on one anecdote; record evidence and propose revisions.

## 10. Standard workflow
The single canonical execution cycle is defined in [Agent Cycle](AGENT_CYCLE.md). Use that sequence; this Standard defines the governing controls and approval gates, not a second workflow.

The TEST, REVIEW and PROVE quality gates are applied within the Agent Cycle's execution, proof and audit steps. They do not create a parallel sequence.

