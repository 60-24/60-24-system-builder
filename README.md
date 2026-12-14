# System Builder — Bootstrap v0.1.1

Minimal, deterministic project-generation foundation.

## Start here
- [Project knowledge](docs/knowledge/README.md) — project scope, lessons, ontology and work protocol.
- [Contributor/AI instructions](AGENTS.md) — canonical repository entrypoint.

## Requirements
- Python 3.11+
- Runtime uses only the Python standard library.

## Quick start
```bash
python -m unittest discover -s tests -v
python -m src.system_builder.cli examples/intent.json ./build-output
```

The builder validates a JSON intent, creates a deterministic build plan, writes only new files beneath the chosen output directory, and emits a SHA-256 manifest.

## Safety boundary
This bootstrap does **not** execute generated code, invoke shell commands, access the network, deploy software, integrate an LLM/agent, or modify its own source. It rejects absolute paths and path traversal, and refuses to overwrite existing generated files or the manifest.

## Current maturity
Bootstrap foundation only. Passing local tests does not imply production readiness. CI evidence is recorded by GitHub Actions after the first push.

## Design principle
Human intent → validated specification → deterministic plan → controlled file generation → verifiable evidence.

## Collaboration standard
All contributors, agents, reviewers and automation working in this repository follow its vendor-neutral standard:
- [AI Collaboration & Engineering Standard](docs/AI_COLLABORATION_STANDARD.md)
- [Agent Cycle v0.2](docs/AGENT_CYCLE.md)
- [Agent operating rules](AGENTS.md)

The standard governs task comprehension, bounded execution, engineering quality, evidence, review and approval gates. It does not grant agents runtime capabilities or permissions.
