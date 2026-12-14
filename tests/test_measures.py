from datetime import date, datetime, timedelta

import polars as pl

from measures import (
    median_time_to_close,
    p90_time_to_close,
    share_within_standard,
    volume,
)


def make_dockets(hours):
    """Closed dockets, all logged at 08:00, with the given waiting times in hours."""
    start = datetime(2026, 7, 22, 8, 0)
    return pl.DataFrame(
        {
            "docket_no": [f"T{i + 1}" for i in range(len(hours))],
            "logged_at": [start] * len(hours),
            "closed_at": [datetime(2026, 7, 22, 8 + h, 0) for h in hours],
        }
    )


def test_median_time_to_close():
    # Waiting times 1, 2, 3, 4 and 10 hours: the middle one is 3.
    assert median_time_to_close(make_dockets([1, 2, 3, 4, 10])) == 3


def test_p90_time_to_close():
    # Ten waiting times, 1 to 10 hours: 9 of the 10 were restored within 9 hours.
    assert p90_time_to_close(make_dockets(list(range(1, 11)))) == 9


def test_p90_with_five_dockets():
    # Five waiting times: the slowest is needed to cover 90 percent.
    assert p90_time_to_close(make_dockets([1, 2, 3, 4, 10])) == 10


def test_share_within_standard():
    start = datetime(2026, 7, 22, 8, 0)
    hours = [1, 2, 3, 5, 10, 20, 30, 40]
    dockets = pl.DataFrame(
        {
            "docket_no": [f"T{i + 1}" for i in range(8)],
            "nature": ["NO SUPPLY"] * 8,
            "area_type": ["urban"] * 4 + ["rural"] * 4,
            "logged_at": [start] * 8,
            "closed_at": [start + timedelta(hours=h) for h in hours],
        }
    )
    # The targets table looks like the client's file, with the hours as text.
    targets = pl.DataFrame(
        {"NATURE": ["NO SUPPLY"], "URBAN_HRS": ["4"], "RURAL_HRS": ["24"]}
    )

    result = share_within_standard(dockets, targets)
    shares = dict(zip(result["area_type"], result["share"]))

    assert shares["urban"] == 0.75  # 3 of 4 restored within 4 hours
    assert shares["rural"] == 0.5  # 2 of 4 restored within 24 hours


def test_volume():
    day1 = datetime(2026, 7, 22, 8, 0)
    day2 = datetime(2026, 7, 23, 9, 0)
    dockets = pl.DataFrame(
        {
            "docket_no": ["T1", "T2", "T3", "T4", "T5"],
            "nature": ["NO SUPPLY", "NO SUPPLY", "NO SUPPLY", "NO SUPPLY", "VOLTAGE"],
            "subdivision": ["HINGNA", "HINGNA", "HINGNA", "KATOL", "HINGNA"],
            "logged_at": [day1, day1, day1, day1, day2],
            "closed_at": [
                day1 + timedelta(hours=2),
                day1 + timedelta(hours=5),
                None,
                day1 + timedelta(hours=1),
                None,
            ],
        }
    )

    result = volume(dockets)
    rows = {
        (r["day"], r["nature"], r["subdivision"]): (r["logged"], r["closed"], r["open"])
        for r in result.iter_rows(named=True)
    }

    # (logged, closed, open) for each day, nature and subdivision
    assert rows[(date(2026, 7, 22), "NO SUPPLY", "HINGNA")] == (3, 2, 1)
    assert rows[(date(2026, 7, 22), "NO SUPPLY", "KATOL")] == (1, 1, 0)
    assert rows[(date(2026, 7, 23), "VOLTAGE", "HINGNA")] == (1, 0, 1)