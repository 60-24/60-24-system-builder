# Human + AI Work Protocol — System Builder

**Status:** operational baseline v0.1. Subordinate to explicit human decisions and approved project contracts.

## Motto
**Maksymalizacja przez minimalizację — małymi krokami, małymi kontraktami.**

## Mandatory start
1. Confirm repository, branch, task ID and base commit.
2. Read AGENTS.md, README.md, relevant code/tests and approved decisions.
3. Inspect existing schemas, examples and tests before designing new ones.
4. Classify REAL_GAP / FEATURE / TODO / OPINION / DUPLICATE / UNKNOWN.
5. Define smallest goal, allowed/forbidden paths, acceptance and stop conditions.

## Small Work Contract
Every non-trivial task records one owner, one observable goal, source, branch/base SHA, allowed/forbidden paths, inputs/outputs/invariants/errors, tests, commands/environment, evidence and handoff.

```yaml
work_packet:
  id: SB-XXX
  owner: human-or-agent
  goal: one-observable-result
  status: OPEN
  baseline: {branch: feature/name, commit: "<sha>"}
  scope: {allowed: [], forbidden: [main, merge, safety-boundary-change]}
  contract: {inputs: [], outputs: [], invariants: [], errors: []}
  acceptance: []
  verification: {command: "...", expected: "..."}
  evidence: []
  stop_if: [scope-expands, authority-unclear, unsafe-side-effect]
```

## Execution
INSPECT → UNDERSTAND → GAP → RED → IMPLEMENT → GREEN → EVIDENCE → STONE.
For defects, RED must fail for the intended reason before implementation. Never manufacture a failure. Documentation changes require factual/link/authority validation.

## Safety and authority
The current bootstrap explicitly does not execute generated code, invoke shell commands, access the network, deploy, integrate LLM/agents or modify its source. Do not weaken these boundaries.

Changes to input/output contracts or generated-file semantics require human review. Any introduction of code execution, shell/network access, deployment, credentials, agent autonomy or permission expansion requires explicit human approval and a dedicated safety contract. Unclear destructive behavior, path escape, overwrite or permission scope means STOP.

Never merge, push to main, rewrite history or change workflows without explicit human authorization. Use a task branch and PR.

## Collaboration and reporting
One task has one owner. Parallel work requires disjoint files/contracts. Share one packet, vocabulary and evidence format. Conflicts go to the human.

Use these work statuses consistently in packets, Issues and handoffs:
- **OPEN:** accepted/recorded; work has not started.
- **IN PROGRESS:** work has started and is active.
- **BLOCKED:** work cannot safely proceed; blocker and required decision are recorded.
- **IN REVIEW:** implementation is submitted and awaiting review or acceptance.
- **VERIFIED:** acceptance checks passed and verification scope/evidence is recorded.
- **DONE:** authorized outcome accepted, required verification complete, and handoff recorded.

OPEN is not DONE. IN REVIEW is not VERIFIED. A commit or green CI alone does not establish DONE.

Report changed paths; commit/PR; exact tests/commands; environment; results; missing evidence; risks; next owner. Local pass is not CI. Unit tests are not production proof.

Update LESSONS_LEARNED.md only after evidence review; improve the smallest preventive instruction, contract, test or schema.
