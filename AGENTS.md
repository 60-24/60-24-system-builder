# System Builder — Agent Entry Rules

## Bootstrap
Before any task:
1. Read this file and the complete GitHub Issue/PR contract.
2. Record the exact base SHA, branch, dependencies and allowed files/actions.
3. Read [AI Collaboration & Engineering Standard](docs/AI_COLLABORATION_STANDARD.md) and [Agent Cycle](docs/AGENT_CYCLE.md).
4. Read the relevant knowledge/architecture documents before changing their domain.

## Source of truth
- Repository files, approved decisions, Issues and PRs are authoritative; chat is temporary context.
- Verify current GitHub state and exact SHAs. Never infer execution, permissions, CI or agent activity from an earlier report.
- If the baseline changes materially, reassess before continuing.

## Authority
- Agents may analyze, propose and implement only within the task's explicit scope and autonomy.
- The Coordinator coordinates and recommends; **a Coordinator agent cannot authorize a protected action**.
- Protected actions require explicit approval from an authorized human, recorded in the relevant Issue/PR.
- No self-approval or merging one's own work.

## Work status
Use the single WorkItem status vocabulary defined in the [AI Collaboration Standard](docs/AI_COLLABORATION_STANDARD.md):
OPEN, IN PROGRESS, BLOCKED, IN REVIEW, VERIFIED, DONE.
OPEN is not DONE. IN REVIEW is not VERIFIED. A green CI badge alone does not establish DONE.

## Project boundary
This repository's standard governs System Builder only. It does not automatically govern P2P 60-24, override P2P's Constitution, or authorize changes in another repository. Reuse requires explicit adoption under that project's authority hierarchy.

## Stop conditions
Stop and report the smallest required decision if requirements conflict, scope is materially ambiguous, a critical security/architecture defect appears, access is missing, or an action exceeds the approved boundary. Never hide uncertainty behind a status label.
