from datetime import datetime

import polars as pl

from measures import median_time_to_close, p90_time_to_close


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