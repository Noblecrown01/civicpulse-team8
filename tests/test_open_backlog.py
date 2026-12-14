from datetime import date, datetime

import polars as pl

from measures import open_backlog


def test_open_backlog():
    dockets = pl.DataFrame(
        {
            "docket_no": ["T1", "T2", "T3", "T4"],
            "logged_at": [
                datetime(2026, 7, 20, 8, 0),
                datetime(2026, 7, 21, 12, 0),
                datetime(2026, 7, 22, 20, 0),
                datetime(2026, 7, 23, 8, 0),
            ],
            "closed_at": [
                datetime(2026, 7, 21, 10, 0),  # closed before the end of 22 July
                datetime(2026, 7, 23, 9, 0),  # still open at the end of 22 July
                None,  # never closed
                None,  # logged the next day, so not yet logged on 22 July
            ],
        }
    )

    result = open_backlog(dockets, date(2026, 7, 22))
    ages = dict(zip(result["docket_no"], result["age_hours"]))

    # T2 waited from 21 July 12:00 to midnight on 22 July: 36 hours.
    # T3 waited from 22 July 20:00 to midnight: 4 hours.
    assert ages == {"T2": 36.0, "T3": 4.0}