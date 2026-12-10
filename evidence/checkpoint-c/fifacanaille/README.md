# Checkpoint C - Philippe Lopes Figueira (@fifacanaille)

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
| `03_final_pull_request.png` | PR #7 `docs: map Bloomberg stage to MarketPulse` (TD09), authored by me, merged by @eltisjalulollari (no formal GitHub review recorded) |
| `04_reproducible_run.png` | Clean run of merged `main` in a fresh clone (`/tmp/marketpulse-repro`) with a new virtual environment (`.venv`): `pip install -r requirements.txt` succeeded, then `python src/main.py` printed the expected result |

Clean-run sequence:

```bash
cd /tmp
git clone -b main https://github.com/eltisjalulollari/esilv-marketpulse-g04-t01 marketpulse-repro
cd marketpulse-repro
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## My contribution (TD09-TD12)

| Lab | Role | Work |
|---|---|---|
| TD09 | Integrator | Wrote the TD10 handoff and clarified the instructor reference location in `docs/BLOOMBERG_FIELD_MAPPING.md`; opened PR #7 |
| TD10 | Reviewer | Merged PR #8 (Bloomberg provider boundary) |
| TD11 | Builder | Wrote the minimal Dash app with the context block and the three indicators in `src/dashboard.py` |
| TD12 | Builder | Rewrote the team `README.md` (provider/mode, install and run commands, environment constraints, evidence location) |

No secret appears in these screenshots.
