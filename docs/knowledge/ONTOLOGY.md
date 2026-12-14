# Knowledge Ontology — System Builder

**Status:** documentation vocabulary v0.1; not a finalized runtime schema or authorization to implement a graph database.

## Boundary
This describes project knowledge, not the ontology of a generated target system. Each target may define its own domain ontology and constraints.

## Entity types
| Entity | Definition | Core fields |
|---|---|---|
| BuilderProject | Builder repository/product | repository, version, status |
| TargetProject | System intended to be built | ID, intent, scope |
| HumanIntent | Human-authored desired outcome | source, statement, constraints |
| Specification | Validated structured intent | schema/version, inputs |
| BuildPlan | Deterministic plan from specification | plan ID, generator version |
| Generator | Component creating output files | version, allowed effects |
| GeneratedArtifact | Produced file | path, hash, media type |
| Manifest | Integrity/provenance record | algorithm, entries, hash |
| Contract | Observable boundary | schema, pre/postconditions |
| Test | Executable contract check | command, expected result |
| Decision | Explicit authorized choice | ID, authority, status |
| WorkItem | Bounded task | ID, owner, scope, status |
| Evidence | Reproducible observation | commit, environment, result |
| Risk | Potential harm/failure | description, mitigation |
| Lesson | Evidence-backed prevention | ID, source, prevention |
| AgentRole | Responsibility/permission boundary | role, allowed/denied actions |
| Session | Work period and handoff | ID, outcome, next step |

## Relations
BuilderProject BUILDS_FOR TargetProject (a build-target relationship only; it grants no ownership, governance or decision authority over the TargetProject); HumanIntent VALIDATED_AS Specification; Specification PRODUCES BuildPlan; BuildPlan EXECUTED_BY Generator; Generator CREATES GeneratedArtifact; Manifest RECORDS_HASH GeneratedArtifact; Contract VERIFIED_BY Test; Test PRODUCES Evidence; Decision AUTHORIZES Contract/WorkItem/Capability; WorkItem CHANGES Component/Contract; Lesson PREVENTS Risk; AgentRole OWNS WorkItem; Session RECORDS Decision/WorkItem/Evidence.

Relations must be explicit and sourceable; folder proximity is not semantic relation.

## Status vocabulary

Status values are scoped by entity type; do not treat every value as one interchangeable task status.

**WorkItem lifecycle:** WorkItem.status uses the six operational statuses defined in the repository's [AI Collaboration Standard](../AI_COLLABORATION_STANDARD.md). Do not redefine those values here. OPEN is not DONE; IN REVIEW is not VERIFIED. DONE requires authorized acceptance, verification evidence and handoff.

**Decision / knowledge lifecycle**:
- PROPOSED
- APPROVED
- REJECTED
- DEFERRED
- SUPERSEDED

APPROVED requires human authority. UNKNOWN means the state is not established and must never be inferred. VERIFIED describes evidence quality, not approval authority; DONE describes completion of a WorkItem, not approval of a Decision.

## Machine-readable record
~~~yaml
id: CONTRACT-001
type: Contract
title: deterministic-plan
status: PROPOSED
version: 0.1
source: [path/to/specification]
inputs: []
outputs: []
invariants: []
relations:
  - predicate: VERIFIED_BY
    target: TEST-001
evidence: []
owner: human-or-role
updated: YYYY-MM-DD
~~~

Use Markdown as human-readable source. Add YAML/JSON only for a real machine consumer and validate against a declared schema. Preserve stable IDs and provenance.
