# Checkpoint C

## Student

- GitHub: @eltisjalulollari
- Team: G04-T01

## Contribution

- TD09 (Checker + Reviewer): added the market instruments table, reviewed PR #7
- TD10 (Builder): wrote bloomberg_provider.py
- TD11 (Integrator): opened PR #9 for the dashboard, added the browser title
- TD12 (Checker + Reviewer): checked the dependencies, did the clean run test, reviewed PR #10

## Work completed

I wrote the Bloomberg provider using the sample file. It gives the rows for AAPL and SP500.
I opened the dashboard PR in TD11. In TD12 I checked requirements.txt and tested the project from a new clone with a new venv.

## Main difficulty

Some prices in the sample were integers, so I had to convert them to float to get the same result as the expected file.

## Evidence

- 01_final_market_data.png: main.py on main
- 02_dash_dashboard.png: the dashboard
- 03_final_pull_request.png: my PR #9
- 04_reproducible_run.png: new clone in /tmp, new venv, pip install, main.py