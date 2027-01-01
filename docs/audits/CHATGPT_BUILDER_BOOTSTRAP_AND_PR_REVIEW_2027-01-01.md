# Independent Read-Only Audit — System Builder Bootstrap and PR Chain

**Date:** 2027-01-01  
**Reviewer:** ChatGPT  
**Status:** NON-NORMATIVE / READ-ONLY / NO MERGE AUTHORITY  
**Repository:** `60-24/60-24-system-builder`  
**Main inspected:** `9bf89d8af0a579103bea9139041f296c5185f502`

## 1. Scope and evidence boundary

Inspected:
- repository metadata, branches, open PRs and issues;
- `README.md`, `src/system_builder/core.py`, `src/system_builder/cli.py`, `tests/test_core.py`, `examples/intent.json`, `.github/workflows/ci.yml`;
- PRs #7–#10 and their exact source/test heads;
- PRs #1, #2, #5 and #11 and the related documentation branches;
- the unmerged parallel-builder-demo and organism-informatics interpretation branches;
- GitHub Actions check-runs for main and PR #7–#10.

The path reproductions below were run in an isolated scratch directory using the exact relevant logic copied from the fetched PR #10 source blob. They were not a rerun of the repository's full test suite or a Windows runtime test.

No source, tests, workflow, issue, PR state, release or main branch was changed.

## 2. Current main — actual capability

Main SHA:
`9bf89d8af0a579103bea9139041f296c5185f502`.

The main tree has 13 items, one CI workflow and one completed successful CI check-run.

The current implementation is a minimal deterministic generator:
`JSON intent → basic validation → sorted build plan → new files under output directory → SHA-256 manifest`.

Runtime uses Python standard library only. The README explicitly excludes:
- generated-code execution;
- shell command invocation;
- network access;
- deployment;
- LLM/agent integration;
- self-modification.

This is a working bootstrap slice, not yet a general metasystem that interprets arbitrary human needs, designs systems, orchestrates agents or verifies arbitrary generated software.

### Main-branch validation gap

In `main`, `load_intent()` checks file-entry types, duplicate paths and the reserved `manifest.json` path. However, public `build_plan()` does not enforce the same checks, and `generate()` calls `build_plan()` directly.

Therefore direct callers can bypass validation. Duplicate outputs may overwrite one another, malformed entries may raise inconsistent exceptions, and a user output named `manifest.json` can conflict with the generated manifest.

Issue #6 correctly records this gap. PRs #7–#10 are an unmerged attempt to close it.

## 3. PR #7–#10 dependency chain

Required base order:
`#7 → #8 → #9 → #10`.

| PR | Exact head | Main change | Recorded tests | CI |
|---|---|---|---:|---|
| #7 | `0a75069c3df2279f229a6a42c4534652a6442897` | Centralize direct-input validation in `build_plan()`; make `load_intent()` delegate | 14 passed | 1/1 |
| #8 | `a8eb98097913025f37e6c3357ecee5918061a3fc` | Reject file/directory prefix collisions and dangling manifest symlink | 16 passed | 1/1 |
| #9 | `c17c04c265648accb7ad21566ddf87e1e6efa9aa` | Strict integer version; dot-only, NUL and invalid UTF-8 validation | 23 passed | 1/1 |
| #10 | `cbda57ef0f7389f25b50b57f454657226a696b9c` | Windows-reserved names, invalid filename characters, trailing dot/space and case-insensitive collisions | 27 passed | 1/1 |

All four PRs are draft and open. Their successful CI evidence is for the stated PR heads, not main. The Builder workflow runs on Ubuntu only. PR #10 explicitly does not claim Windows runtime validation.

## 4. New finding in PR #10 — reserved manifest namespace is incomplete

Inspected PR #10 source blob:
`d73ec49ebf166cbda638d320e3b2f0e380d43f98`.

The implementation rejects an exact case-insensitive alias of `manifest.json`, but does not reserve descendants of that path.

### Reproduction

Input:
```python
{
    "version": 1,
    "files": [
        {"path": "manifest.json/child.txt", "content": "x"}
    ]
}
```

Observed against the fetched PR #10 validation/generation logic in an isolated temporary directory:
1. `build_plan()` accepts the path.
2. `generate()` creates `out/manifest.json/`.
3. It writes `out/manifest.json/child.txt`.
4. The later write of the generated root manifest fails with `IsADirectoryError`.
5. The child file remains: output is partial despite the input being invalid for the reserved manifest namespace.

The case-insensitive variant `Manifest.json/child.txt` is also accepted by the lexical validator.

This is a concrete remaining defect in PR #10 and also remains unguarded in current main. It means the PR chain does not yet fully protect the generated manifest path.

### Required regression contract

Before accepting the chain, tests should establish that:
- `manifest.json` and every descendant path under `manifest.json/` are rejected;
- the same applies case-insensitively (e.g. `Manifest.json/child.txt`);
- `build_plan()` and `load_intent()` reject the input;
- `generate()` rejects it before creating the output directory or any child file.

The manifest is a reserved root file, not merely a reserved exact filename.

## 5. New finding in PR #10 — Windows control characters are not rejected

The PR #10 invalid-character set is `<>:"|?*`, and it rejects NUL separately. It does not reject the remaining ASCII control characters U+0001–U+001F, which Windows filenames do not permit.

The fetched validator accepts examples such as:
- `bad\x01.txt`;
- `bad\x1f.txt`.

This was checked against the validator logic in an isolated scratch reproduction. No Windows runtime test was performed.

### Required regression contract

Reject U+0001–U+001F in every path component and add deterministic tests. Then run the path-validation suite on Windows CI as well as Linux. Until that exists, the term “portable output path rules” is not fully evidenced.

## 6. Other reviewed PR-chain observations

- PR #7 correctly centralizes entry validation for the public planning boundary.
- PR #8 correctly handles user file/directory prefix collisions and dangling `manifest.json` symlinks.
- PR #9 correctly distinguishes integer version `1` from `True` and `1.0`, and checks UTF-8 encodability before output.
- PR #10 adds useful Windows reserved-name, invalid-character, trailing-dot/space and case-insensitive collision checks, but the two findings above remain.
- The test suite is still small and deterministic. The additional validation cases are valuable; they do not prove general system-generation capability.

## 7. Governance and documentation state

### Current main

Main contains no `AGENTS.md`, knowledge base or agent operating standard. The README is the active user-facing boundary.

### Unmerged documentation chain

- PR #2 adds `AGENTS.md`, `docs/AI_COLLABORATION_STANDARD.md` and `docs/AGENT_CYCLE.md`.
- PR #5 is based on PR #2 and adds the knowledge index, lessons register, documentation ontology and work protocol.
- PR #1 is based on PR #5 and adds the task packet / evidence report / independent review templates.

Review order is #2 → #5 → #1. These are drafts and do not govern main until accepted. Their content preserves human approval, one accountable owner, bounded tasks, evidence levels E0–E4 and the prohibition on an agent acting as Coordinator to authorize protected actions.

The proposed Builder knowledge ontology is explicitly a documentation vocabulary, not a target system's runtime ontology or a graph database implementation.

PR #11 is an independent, non-draft but unmerged shared systems-thinking document. It preserves separate repositories and does not authorize shared code or runtime.

### Concept branches

- `work/2026-12-22-parallel-builder-demo` adds only `docs/prototypes/BUILDER_DEMO_BASELINE_AND_NEXT_GAP.md`. It proposes a one-cycle generation demonstration; it does not contain a generated demo artifact or proof that the proposed end-to-end demonstration was run.
- `docs/organism-informatics-interpretation-v0.1` contains a PROPOSED / non-normative interpretation of organism-inspired informatics. It explicitly does not approve a runtime architecture or authorize cells, event buses, registries, agent runtimes, self-modification or execution.
- These branches are useful research/documentation sources, not implemented capabilities or approved architecture.

## 8. Pilot issue status

Builder Issue #4 proposes P2P Issue #31 as a low-risk, unclaimed pilot target, but P2P Issue #31 is already being addressed by PRs #32 and #37. The proposed target is therefore no longer unclaimed.

Do not start the pilot against #31 as written. A human should select another genuinely unclaimed low-risk task or explicitly revise the pilot contract. P2P Issue #22 (response authentication/server pinning) is not a suitable low-risk substitute because it is a YELLOW security/protocol design concern.

## 9. Conclusions and next bounded step

1. The Builder remains a small deterministic generator, not the general system-building metasystem.
2. Issue #6 is a real main-branch gap; PRs #7–#10 make substantial progress but remain unmerged.
3. PR #10 has two concrete residual gaps: manifest namespace descendants and Windows control characters.
4. The current Builder CI is Linux-only; cross-platform path claims need Windows evidence.
5. The governance and knowledge docs are useful but remain unmerged and must be adopted in dependency order.
6. The parallel demo is a proposal, not a completed runtime demonstration.
7. Keep Builder and P2P as separate repositories and sources of truth. P2P can be a future Builder target without being a Builder runtime dependency.

**Recommended next bounded task:** an independent review/repair proposal for PR #10's two path-validation gaps, with tests first and Linux + Windows verification. Do not edit the existing PR, create a new code PR, merge or change main without the required human approval.

## 10. Actions taken

- Read-only audit of current main, PRs, issues, branches, code and CI evidence.
- Isolated reproduction of the manifest-descendant partial-output case using the fetched PR #10 logic.
- Static reproduction that the PR #10 path validator accepts ASCII control characters U+0001 and U+001F.
- No source/test/workflow changes; no issue or PR comments; no merge; no release.
- This report is stored on a separate documentation branch only.

**Audit outcome:** INSPECT / UNDERSTAND / GAP mapping complete for the Builder bootstrap and open PR chain. Implementation remains unchanged.
