# System Builder Demo — baseline and next evidence gap

**Date:** 2026-12-22  
**Status:** INSPECT / UNDERSTAND — documentation work, no runtime changes  
**Repository:** 60-24/60-24-system-builder  
**Baseline reference:** main commit 9bf89d8af0a579103bea9139041f296c5185f502.

## 1. What exists

The current main README identifies the project as System Builder — Bootstrap v0.1.1.

The bootstrap:
1. reads a JSON intent;
2. validates the basic intent and file entries;
3. builds a deterministic file plan;
4. writes new files under a selected output directory;
5. emits a SHA-256 manifest.

Runtime dependencies are Python standard library only (Python 3.11+).

The current safety boundary is explicit: the bootstrap does not execute generated code, invoke shell commands, access the network, deploy software, integrate an LLM/agent or modify its own source. It rejects absolute paths and traversal and refuses to overwrite existing output files or the manifest.

This is a genuine minimal generator foundation. It is not yet the general metasystem that transforms arbitrary human needs into verified systems.

## 2. Main-branch code inspected

The following files were fetched from main:
- src/system_builder/core.py — blob SHA a4cd94d0eeccb85f431194fa123591fed2979e61;
- src/system_builder/cli.py — blob SHA 85c9b24da5e58a8b0cfe911145ea35d7899b21a5;
- tests/test_core.py — blob SHA bc76cc1ea987159a5041cf14b671004fae25fdf6.

The inspected core is a small JSON-intent → deterministic-plan → file-generation implementation. The fetched main test file covers valid intent, wrong version, absolute path, parent traversal, sorting, manifest hash and refusal to overwrite.

## 3. CI and change boundary

The connected GitHub workflow lookup returned a completed successful System Builder CI run for baseline commit 9bf89d8af0a579103bea9139041f296c5185f502 (run 44299672187). The combined commit-status endpoint returned no status entries; the workflow-run result is the evidence available in this audit.

PRs #7–#10 are open and contain additional validation/hardening proposals with a dependency chain. They are not part of the inspected main baseline. Their reported CI success applies to their stated PR heads, not automatically to main. PR #11 is a separate shared-systems-thinking documentation proposal and is also unmerged.

Do not describe the PR chain as implemented in main. Review the dependency order and exact current heads before relying on it.

## 4. Proposed next demonstrator — one controlled generation cycle

Keep the first Builder demo intentionally small:

Human-authored intent → validated input → deterministic build plan → generated files → SHA-256 manifest → independent verification.

Candidate acceptance contract:
1. Use one small, versioned JSON intent.
2. Generate a small output tree in a fresh temporary directory.
3. Confirm exact expected paths and contents.
4. Independently recompute each SHA-256 and compare it with the manifest.
5. Confirm that a second run refuses to overwrite existing outputs.
6. Exercise invalid path and malformed input cases.
7. Record exact commit, command, Python version, output tree, test results and limitations.

This is a proposed demonstration contract, not a claim that this exact end-to-end run has been executed in this session.

## 5. Important next engineering question

Before expanding the Builder into a general system-building workflow, reconcile the main baseline with the open hardening PR chain (#7 → #8 → #9 → #10). In particular, distinguish:
- validation performed by load_intent();
- validation guaranteed for direct build_plan() / generate() calls;
- cross-platform path collision rules;
- the guarantee that invalid plans are rejected before any output is written.

Do not merge or cherry-pick the chain automatically. Inspect exact heads, bases, dependencies, tests and review status first.

## 6. Future metasystem boundary

The broader Builder vision remains:

Human intent → understanding → specification → impact analysis → plan → implementation → tests → evidence → human approval → delivery.

The current Bootstrap implements only a narrow, deterministic file-generation slice of this flow. It does not yet provide general semantic interpretation, autonomous architecture design, agent orchestration, execution of generated code or self-modification.

Builder remains a separate project. P2P is a candidate first system to be built with Builder, not a runtime dependency of Builder and not proof that the general Builder already exists.

## 7. Safety boundary

This document does not authorize changes to main, source code, workflows, permissions, PRs or merges. No Builder code was changed by this documentation work.

## 8. Sources

- README.md at baseline main.
- src/system_builder/core.py, cli.py and tests/test_core.py at baseline main.
- GitHub Actions System Builder CI run 44299672187 for baseline commit 9bf89d8af0a579103bea9139041f296c5185f502.
- Open PRs #7–#11 and their reported head-specific evidence.
- MASTER_PROJECT_PLAN_AND_BOOTSTRAP.md and P2P_60-24_STAN_DWUTOROWY_2026-12-19.md in the ChatGPT Library.

**Next state:** Builder Bootstrap exists and has a successful recorded CI run; the general metasystem is a broader target. The next safe step is a bounded reproducible demo and audit of the pending validation chain.
