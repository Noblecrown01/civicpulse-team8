from datetime import datetime

import polars as pl

from measures import median_time_to_close


def make_dockets():
    """Five closed dockets with known waiting times: 1, 2, 3, 4 and 10 hours."""
    start = datetime(2026, 7, 22, 8, 0)
    hours = [1, 2, 3, 4, 10]
    return pl.DataFrame(
        {
            "docket_no": ["T1", "T2", "T3", "T4", "T5"],
            "logged_at": [start] * 5,
            "closed_at": [datetime(2026, 7, 22, 8 + h, 0) for h in hours],
        }
    )


def test_median_time_to_close():
    # Waiting times 1, 2, 3, 4 and 10 hours: the middle one is 3.
    assert median_time_to_close(make_dockets()) == 3