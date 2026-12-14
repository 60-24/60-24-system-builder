# Lessons Learned — System Builder

**Status:** living register v0.1. Process prevention, not blame or architecture approval.

## Entry contract
Every concrete incident needs ID, date/session, source/evidence, observed fact, root cause if known, impact, prevention, verification and status. Hypotheses must be labeled. Missing evidence means NEEDS_EVIDENCE.

## Initial prevention rules
| ID | Risk pattern | Prevention | Verification |
|---|---|---|---|
| LRN-001 | Confusing builder and target system | Separate how a system is built from what is being built; name both explicitly. | Check repository, target and task scope. |
| LRN-002 | Treating proposal as implemented capability | Classify IMPLEMENTED / PROPOSED / PLANNED / DEFERRED / UNKNOWN. | Inspect code, tests and README. |
| LRN-003 | Assuming safety from design intent | Test path traversal, overwrite refusal, output boundary and forbidden side effects. | Inspect tests and exact commit. |
| LRN-004 | Adding autonomy before deterministic foundations | Prove intent validation, deterministic planning, safe generation and manifest integrity first. | Small contract tests per pipeline stage. |
| LRN-005 | Expanding task beyond one contract | One owner, bounded work packet, explicit paths and acceptance. | Review diff against packet. |
| LRN-006 | Duplicating schemas/abstractions | Search existing code, examples, tests and docs before adding types. | Link inspected artifacts and justify new abstraction. |
| LRN-007 | Losing provenance of generated output | Preserve source intent, generator version, deterministic plan and SHA-256 manifest. | Rebuild and compare outputs/manifests. |
| LRN-008 | Completion without handoff | Record commit, tests, limits, risks and next action. | New contributor can reproduce result. |

## Incident log
No individual incident is marked verified in this baseline. Add entries only after inspecting source evidence.

| ID | Date/session | Source/evidence | Observed fact | Root cause | Prevention | Status |
|---|---|---|---|---|---|---|
| — | — | — | No verified incident entries yet | — | — | EMPTY_REGISTER |

## Learning loop
OBSERVATION → EVIDENCE → CLASSIFICATION → ROOT-CAUSE ANALYSIS → PREVENTIVE RULE → TEST/CHECK → REVIEW → UPDATE.

A lesson should improve a contract, test, instruction, schema, CI check or handoff. Link to existing rules instead of duplicating them.