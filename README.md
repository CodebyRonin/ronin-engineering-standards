# Ronin Engineering Standard (RES)

A language-agnostic engineering governance framework for human and AI-assisted software development.

**Version 0.1.0 · Draft for owner acceptance · CodeByRonin**

Build useful software responsibly, deliberately and with evidence. RES is a language-independent development standard for humans and AI agents. It governs how work is designed, implemented, verified, shipped and maintained; it is not an application runtime, a certification or a substitute for engineering judgment.

## Start here

1. Read the [Constitution](PRINCIPLES.md) and [governance rules](GOVERNANCE.md).
2. Read the [adoption guide](ADOPTION.md) and create a project contract from [PROJECT.md](templates/PROJECT.md).
3. Copy the appropriate [agent instructions](templates/AGENTS.md) and optional tool adapters into the project; make the selected RES revision available locally.
4. Choose a risk tier, record applicable standards and profiles, and baseline existing gaps. Review the [standards index](standards/README.md).
5. Follow the relevant [workflow](workflows/README.md). Record evidence using the [templates](templates/README.md).

## Repository map

| Location | Purpose |
|---|---|
| [PRINCIPLES.md](PRINCIPLES.md) | Foundational principles and decision hierarchy |
| [GOVERNANCE.md](GOVERNANCE.md) | Requirements, applicability, risk, exceptions and release rules |
| [standards/](standards/README.md) | Canonical numbered engineering requirements |
| [workflows/](workflows/README.md) | Risk-adjusted delivery, review and incident procedures |
| [profiles/](profiles/README.md) | Technology and domain-specific guidance |
| [templates/](templates/README.md) | Project, agent, plan, PR, decision, exception, release and audit artifacts |
| [examples/](examples/README.md) | Example adoption for a utility and a hosted service |
| [AGENTS.md](AGENTS.md) | Instructions for working on RES itself |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |

## Validate this repository

Python 3.10+; no third-party dependencies required. From the repository root:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

A lightweight GitHub Actions workflow validates pull requests to `main` and supports manual runs. See the [workflow results](https://github.com/CodebyRonin/ronin-engineering-standards/actions/workflows/validate.yml) for current CI evidence.

The validator checks the standards repository's structure, rule identifiers, revision and local Markdown link targets. It does **not** certify a consuming application's compliance, inspect application code, or prove that an AI followed these instructions.

## Status and distribution

This is an initial, unapproved draft. The repository is [CodebyRonin/ronin-engineering-standards](https://github.com/CodebyRonin/ronin-engineering-standards) and is public. No license has been selected. Importing this draft does not mark it as an accepted normative release. The framework is independent of any single CodeByRonin product. Do not include secrets, client records or private project implementation details in RES.
