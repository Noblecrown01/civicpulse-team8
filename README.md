# CivicPulse Phase 1: Service Analytics (Team No 8)

Client: Vidarbha Urja Vitaran Limited (simulated). The client wants to know whether rural consumers wait longer for power restoration than the standard allows, and where.

## What is in this repository

- `measures.py`: the five measures, each defined once: `volume`, `median_time_to_close`, `p90_time_to_close`, `open_backlog` and `share_within_standard`. It also has the client's rules: `batch_closed` (flags dockets closed exactly at 08:00, 16:00 or 00:00), `add_area_type` (rural or urban; unknown cases are set aside with a reason code, not guessed), `count_set_aside` and `add_storm_flag`.
- `tests/`: a test for each measure and rule, using small hand-made tables with known answers.
- `decision_log.md`: every decision, with the client's confirmation and the date.

## How to run the tests

Windows, from the repository folder:

```
py -m venv .venv
.venv\Scripts\python.exe -m pip install polars pytest
.venv\Scripts\python.exe -m pytest
```

Expected result: all tests pass (12 at the time of writing).

## Data and privacy

The client's raw files contain personal data (names and phone numbers), so they are kept outside this repository. No passwords or keys are stored here.

## Status

Waiting for the client's storm dates and the field that marks planned shutdowns, so those two rules are not finished yet. The client's final position on the two area-type gaps is also pending.