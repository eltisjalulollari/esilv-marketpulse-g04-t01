# Checkpoint C - Loric Lefevre (@l-lfv)

Team: G04-T01 - MarketPulse
Status: READY

## Final provider / mode

Bloomberg stage - APPROVED_SAMPLE (instructor-approved teaching sample).
Live Bloomberg connectivity is not demonstrated.

## Evidence files

| File | What it shows |
|---|---|
| `01_final_market_data.png` | `python src/main.py` on merged `main`: provider label, AAPL vs SP500, 1 month, Daily, +6.48% / +2.15% / +4.33 pts |
| `02_dash_dashboard.png` | `python src/dashboard.py`: context, the 3 performance values, base-100 chart with AAPL and SP500 starting at 100 |
| `03_final_pull_request.png` | PR #8 `feat: add Bloomberg provider boundary` (TD10), authored by me, reviewed by @fifacanaille, merged |
| `04_reproducible_run.png` | Clean run of merged `main` in a fresh clone (`/tmp/marketpulse-repro`) with a new virtual environment (`.venv`): `pip install -r requirements.txt` succeeded, then `python src/main.py` printed the expected result |

Clean-run sequence:

```bash
cd /tmp
git clone -b main https://github.com/eltisjalulollari/esilv-marketpulse-g04-t01.git marketpulse-repro
cd marketpulse-repro
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## My contribution (TD09-TD12)

| Lab | Role | Work |
|---|---|---|
| TD09 | Builder | Created the `docs/bloomberg-mapping` branch and the document skeleton; inspected `AAPL US Equity`; wrote the Field mapping table |
| TD10 | Integrator | Created `feature/bloomberg-provider`; wrote `build_market_snapshot()` and the new `main()` in `src/main.py`; opened and handled PR #8 |
| TD11 | Checker + Reviewer | Recorded `dash` and `plotly` in `requirements.txt`; compared terminal vs dashboard values; ran the isolation check; reviewed the dashboard PR |
| TD12 | Integrator | Created `feature/final-integration`; checked repository cleanup and the final provider/mode; opened and merged PR #10 |

No secret appears in these screenshots.
