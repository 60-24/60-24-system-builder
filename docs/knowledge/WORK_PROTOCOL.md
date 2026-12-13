# Human + AI Work Protocol — System Builder

**Status:** operational baseline v0.1. Subordinate to the repository's AI Collaboration Standard and explicit human decisions.

## Motto
**Maksymalizacja przez minimalizację — małymi krokami, małymi kontraktami.**

## Mandatory start
1. Confirm repository, branch, task ID and exact base commit.
2. Read repository [AGENTS.md](../../AGENTS.md), [AI Collaboration Standard](../AI_COLLABORATION_STANDARD.md), [Agent Cycle](../AGENT_CYCLE.md), relevant code/tests and approved decisions.
3. Inspect existing schemas, examples and tests before designing new ones.
4. Classify REAL_GAP / FEATURE / TODO / OPINION / DUPLICATE / UNKNOWN.
5. Define the smallest observable goal, owner/role, autonomy zone, allowed/forbidden paths, acceptance and stop conditions.

## Small Work Contract
Every non-trivial task records one owner, one role, one autonomy zone, one observable goal, source, branch/base SHA, allowed/forbidden paths, inputs/outputs/invariants/errors, tests, commands/environment, evidence and handoff.

```yaml
work_packet:
  id: SB-XXX
  owner: human-or-agent
  role: implementer
  autonomy_zone: GREEN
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

The six WorkItem statuses are defined once in the [AI Collaboration Standard](../AI_COLLABORATION_STANDARD.md). Decision/knowledge lifecycle values are separate and defined in [Ontology](ONTOLOGY.md).

## Execution
Use the single canonical sequence in the [Agent Cycle](../AGENT_CYCLE.md). For defects, the test must fail for the intended reason before implementation. Never manufacture a failure. Documentation changes require factual, link and authority validation.

## Safety and authority
The current bootstrap explicitly does not execute generated code, invoke shell commands, access the network, deploy, integrate LLM/agents or modify its source. Do not weaken these boundaries without explicit human approval and a dedicated safety contract.

Changes to input/output contracts or generated-file semantics require human review. Any introduction of code execution, shell/network access, deployment, credentials, agent autonomy or permission expansion requires explicit approval from an authorized human. Unclear destructive behavior, path escape, overwrite or permission scope means STOP.

Protected actions require explicit approval from an authorized human, recorded in the relevant Issue/PR. An agent acting as Coordinator cannot grant approval. Never merge, push to main, rewrite history or change workflows without that approval. Use a task branch and PR.

## Collaboration and reporting
One task has one accountable owner. Parallel work requires disjoint files/contracts. Share one packet, vocabulary and evidence format. Conflicts go to an authorized human.

Report changed paths; commit/PR; exact tests/commands; environment; results; missing evidence; risks; next owner. Local pass is not CI. Unit tests are not production proof.

Update LESSONS_LEARNED.md only after evidence review; improve the smallest preventive instruction, contract, test or schema.
