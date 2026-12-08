# Automarket

An agentic B2B marketing operations platform. Portfolio reference implementation: synthetic business data, sandbox-first integrations, governed actions, measurable evaluations.

## Start here
- [Project charter](docs/product/PRD.md)
- [Architecture](docs/architecture/SYSTEM.md)
- [Design target](docs/design/DESIGN.md)
- [Engineering roadmap](engineering/state.json)
- [Agent instructions](AGENTS.md)

## Run the engineering control plane

Python 3.10+; no dependencies required.

```sh
python -m engineering.studio
```

Open http://127.0.0.1:8501. This is a local, read-only internal dashboard; it reads the repository's actual state and evidence on every refresh.

Open http://127.0.0.1:8501/prototype for the separate interactive product design prototype. It uses fictional fixtures, not live campaigns or agents.

```sh
python -m engineering.check
python -m unittest discover -s tests -v
```

## Development status

M0 discovery and design review is pending owner approval. Product workflows and external API integrations are not implemented. No credentials are required for this foundation.

## Safe operating model
Use test tenants and synthetic accounts only. Never commit credentials, real contact information or employer data. No real outreach or ad-spend actions without explicit authorization. Track test results, decisions, and milestone status in Git rather than chat memory.
