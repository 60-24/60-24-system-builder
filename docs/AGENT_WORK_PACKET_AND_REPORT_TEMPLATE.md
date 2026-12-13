# Agent Work Packet and Evidence Report Template

**Purpose:** Reusable task/report template for System Builder. Normative roles, autonomy zones, work statuses, approval gates and execution cycle are defined once in the repository's [AI Collaboration Standard](AI_COLLABORATION_STANDARD.md) and [Agent Cycle](AGENT_CYCLE.md). The machine-readable work contract is defined in [Work Protocol](knowledge/WORK_PROTOCOL.md).

## A. Task packet (coordinator fills before delegation)

- **Task ID / Issue:**
- **Project / repository:**
- **Parent goal / intended outcome:**
- **Base branch / exact SHA:**
- **Assigned owner and role:**
- **Objective:** one bounded observable result
- **Allowed paths/actions:**
- **Forbidden paths/actions:**
- **Autonomy zone:** as defined by AI Collaboration Standard
- **Acceptance criteria:** observable, testable statements
- **Required evidence:** commands, test cases, artifacts, CI link
- **Dependencies:**
- **Stop conditions:**
- **Expected output:** PR, report, test artifact, or proposal

## B. Agent completion report (executor fills)

### Work status
Choose one WorkItem status from the AI Collaboration Standard. Do not redefine status values in task reports.

### Scope and baseline
- Task ID / Issue:
- Repository:
- Branch:
- Base SHA:
- Final SHA (if changes):
- Scope completed:

### Changes
- Files changed and purpose:
- PR / commit link:

### Evidence
For every check, report:
- Exact command or CI link:
- Environment / runner:
- Exact tested SHA:
- Result:
- Test count and failures, if applicable:

Do not claim execution for checks not actually run. Distinguish local evidence from CI evidence and reported evidence from independently reproduced evidence.

### Findings and unresolved items
- Verified facts:
- Assumptions:
- Risks:
- Known limitations:
- Blockers:

### Next step
One bounded, dependency-aware recommendation. Do not silently expand scope.

## C. Independent reviewer report

- Exact PR and head SHA reviewed:
- Scope actually inspected:
- Findings, each with file/line or reproducible evidence:
- Acceptance criteria: PASS / FAIL / NOT VERIFIED (individually)
- Test evidence checked:
- Residual risk:
- Recommendation: READY FOR HUMAN DECISION / CHANGES REQUIRED / BLOCKED

Reviewer must inspect artifacts and diff; an executor's narrative alone is not evidence. The reviewer should be independent of the implementer.

## D. Authority reference

Follow the AI Collaboration Standard for autonomy zones and approval gates. A Coordinator agent cannot authorize protected actions. Protected actions require explicit approval from an authorized human, recorded in the relevant Issue/PR. This template grants no additional authority.

## E. Evidence matrix (when useful)

| Requirement | Test/check | Evidence (SHA/run/command) | Risk/limitation | Status |
|---|---|---|---|---|
| | | | | |

Use only rows relevant to the task; do not duplicate established test reports.

## F. Test-safety note

- Use project test helpers and isolated temporary directories.
- Cleanup must be scoped to the test-owned path; never target a home directory or other broad path.
- Report the exact environment and cleanup behavior when relevant.

## G. Audit baseline

- Audited commit SHA (freeze scope):
- Exact files/areas inspected:
- Evidence independently checked:
- Tests rerun / not rerun:
- Findings (severity, location, scenario, evidence):
- Untested areas / limits:
- Recommendation: READY FOR HUMAN DECISION / CHANGES REQUIRED / BLOCKED
