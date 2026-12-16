from datetime import datetime

import polars as pl

from measures import batch_closed, share_within_standard


def test_batch_closed_flag():
    dockets = pl.DataFrame(
        {
            "closed_at": [
                datetime(2026, 7, 22, 8, 0),  # 08:00, flagged
                datetime(2026, 7, 22, 16, 0),  # 16:00, flagged
                datetime(2026, 7, 23, 0, 0),  # 00:00, flagged
                datetime(2026, 7, 22, 8, 1),  # one minute late, not flagged
                datetime(2026, 7, 22, 15, 59),  # one minute early, not flagged
                None,  # still open, not flagged
            ]
        }
    )
    flags = dockets.select(batch_closed().alias("flag"))["flag"].to_list()
    assert flags == [True, True, True, False, False, False]


def test_share_with_and_without_batch_closed():
    dockets = pl.DataFrame(
        {
            "docket_no": ["T1", "T2", "T3", "T4"],
            "nature": ["NO SUPPLY"] * 4,
            "area_type": ["urban"] * 4,
            "logged_at": [
                datetime(2026, 7, 22, 12, 30),
                datetime(2026, 7, 22, 12, 30),
                datetime(2026, 7, 21, 22, 0),
                datetime(2026, 7, 22, 9, 0),
            ],
            "closed_at": [
                datetime(2026, 7, 22, 14, 30),  # 2 hours, within 4
                datetime(2026, 7, 22, 16, 0),  # 3.5 hours, within 4, batch-closed
                datetime(2026, 7, 22, 8, 0),  # 10 hours, late, batch-closed
                datetime(2026, 7, 22, 11, 0),  # 2 hours, within 4
            ],
        }
    )
    targets = pl.DataFrame(
        {"NATURE": ["NO SUPPLY"], "URBAN_HRS": ["4"], "RURAL_HRS": ["24"]}
    )

    with_all = share_within_standard(dockets, targets)
    without = share_within_standard(dockets, targets, exclude_batch_closed=True)

    assert with_all["share"][0] == 0.75  # 3 of 4 within the standard
    assert without["share"][0] == 1.0  # T1 and T4 only, both within