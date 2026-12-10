# MarketPulse — Team G04-T01

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](docs/labs/README.md)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](docs/01_STUDENT_ONBOARDING.md)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)

**MarketPulse** is the team project of the ESILV A4 module *Python, Git, Linux* (MESIFI472326).

It answers one business question:

> Is the instrument outperforming or underperforming its benchmark over the same period and frequency?

The application acquires market data from a provider, normalizes it to one canonical row format, computes the shared analytics once, and presents the same result in the terminal and in a Dash dashboard.

## Market configuration

| Role | Canonical ticker | Name | Yahoo symbol | Bloomberg identifier |
|---|---|---|---|---|
| Instrument | `AAPL` | Apple Inc. | `AAPL` | `AAPL US Equity` |
| Benchmark | `SP500` | S&P 500 | `^GSPC` | `SPX Index` |

- Lookback: **1 month**
- Interval: **Daily**

Provider symbols stay inside `src/providers/`. `analytics.py` only ever sees `AAPL` and `SP500`.

## Provider and access mode

The final release runs with:

```text
Bloomberg stage - APPROVED_SAMPLE
```

- Input: `data/sample/bloomberg_reference_sample.json`, an instructor-approved teaching sample.
- Expected canonical output: `data/sample/bloomberg_reference_expected.json` (42 rows, 21 AAPL + 21 SP500).
- **Live Bloomberg connectivity is not demonstrated.** The sample keys (`observation_date`, `close_value`, …) are teaching wrapper keys, not Bloomberg field mnemonics.
- The full field mapping is documented in [docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).

The Yahoo Finance provider (`src/providers/yahoo_provider.py`, TD08) is kept in the repository, but it is not used by the final `main.py`.

## Architecture

```text
provider input  ->  src/providers/  ->  canonical rows  ->  src/analytics.py  ->  build_market_snapshot()  -+->  terminal (src/main.py)
                                                                                                           +->  Dash (src/dashboard.py)
```

```text
src/
├── main.py                  build_market_snapshot() + terminal output
├── analytics.py             alignment, period return, base 100, relative performance
├── dashboard.py             Dash presentation, consumes the snapshot only
└── providers/
    ├── __init__.py
    ├── yahoo_provider.py    Yahoo Finance via yfinance (TD08)
    └── bloomberg_provider.py  Bloomberg stage, APPROVED_SAMPLE (TD10)
```

Every provider returns rows with exactly these keys:

| Key | Type | Example |
|---|---|---|
| `date` | str | `"2026-09-01"` |
| `ticker` | str | `"AAPL"` or `"SP500"` |
| `open`, `high`, `low`, `close` | float | `250.0` |
| `volume` | int | `38000000` |

The dashboard never calls a provider and never recomputes a return: it only reads `build_market_snapshot()`.

## Installation

Requirements: Python 3 and `pip`. Run every command **from the repository root**.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Direct dependencies (`requirements.txt`): `yfinance`, `dash`, `plotly`.

## Run

Terminal:

```bash
python src/main.py
```

Expected output with the approved sample:

```text
=== MarketPulse ===

Provider
Bloomberg stage - APPROVED_SAMPLE

Market configuration
Instrument : AAPL - Apple Inc.
Benchmark  : S&P 500
Period     : 1 month
Interval   : Daily

Instrument return : +6.48%
Benchmark return  : +2.15%

Relative performance
AAPL vs SP500 : +4.33 percentage points
```

Dashboard:

```bash
python src/dashboard.py
```

Open the URL printed by Dash (`http://127.0.0.1:8050/`). Stop the server with `Ctrl+C`.

## Environment constraints

- Paths are relative: run the commands from the repository root, otherwise the sample files are not found.
- **GitHub Codespaces:** `127.0.0.1:8050` is not reachable directly. Open the **Ports** tab and open the forwarded port **8050** in the browser.
- **Bloomberg LIVE** requires the instructor-approved Bloomberg environment (ESILV Bloomberg room). It is not part of this release.
- The Yahoo provider needs internet access. It is not called by the final release.

## Continuous integration

Two GitHub Actions workflows protect the project:

| Workflow | Runs on | Jobs |
|---|---|---|
| `.github/workflows/ci.yml` | every push on a branch and every pull request | `lint` (ruff check + ruff format --check), then `test` (pytest) |
| `.github/workflows/release.yml` | every merge into `main` | reruns `ci.yml`, then `version` and `tag` |

- `main` is protected: a pull request can only be merged when `lint` and `test` are green.
- Pull requests are merged with **Squash and merge**, so the PR title becomes the commit message on `main`. Titles follow Conventional Commits.
- `scripts/next_version.sh` reads the commit messages since the last tag and computes the next SemVer version:

| Title starts with | Version change | Example |
|---|---|---|
| `fix:` | PATCH | `v0.2.0` → `v0.2.1` |
| `feat:` | MINOR | `v0.1.0` → `v0.2.0` |
| `feat!:` or `BREAKING CHANGE` | MAJOR | `v0.2.1` → `v1.0.0` |
| `docs:`, `test:`, `ci:`, `chore:` | none | no tag |

The `tag` job then pushes an annotated tag created by `github-actions[bot]`.

Run the same checks locally before pushing:

```text
python -m pip install -r requirements.txt
ruff check .
ruff format --check .
pytest -q
```

## Team

| Member | GitHub |
|---|---|
| Eltisja Lulollari | @eltisjalulollari |
| Philippe Lopes Figueira | @fifacanaille |
| Loric Lefevre | @l-lfv |

Team roles and working agreement: [TEAM-g04-t01.md](TEAM-g04-t01.md).

## Evidence

Each student stores their own checkpoint evidence under their GitHub username:

```text
evidence/checkpoint-b/<github-username>/
evidence/checkpoint-c/<github-username>/
```

Evidence rules: [docs/04_CHECKPOINTS_AND_EVIDENCE.md](docs/04_CHECKPOINTS_AND_EVIDENCE.md).
