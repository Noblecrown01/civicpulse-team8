from datetime import datetime

import polars as pl

from measures import share_within_standard


def test_set_aside_dockets_are_left_out_of_the_share():
    dockets = pl.DataFrame(
        {
            "nature": ["NO SUPPLY", "NO SUPPLY", "NO SUPPLY"],
            "area_type": ["urban", "rural", None],
            "logged_at": [datetime(2026, 7, 1, 1, 0)] * 3,
            "closed_at": [datetime(2026, 7, 1, 3, 0)] * 3,
        }
    )
    targets = pl.DataFrame(
        {"NATURE": ["NO SUPPLY"], "URBAN_HRS": ["4"], "RURAL_HRS": ["24"]}
    )
    result = share_within_standard(dockets, targets)
    assert result.height == 2
    assert set(result["area_type"].to_list()) == {"urban", "rural"}

def test_set_aside_dockets_are_counted_by_reason():
    from measures import count_set_aside

    dockets = pl.DataFrame(
        {
            "area_reason": [
                "AREA_NO_SUBDIVISION",
                "AREA_BLANK_CATEGORY",
                "AREA_NO_SUBDIVISION",
                None,
            ]
        }
    )
    result = count_set_aside(dockets)
    assert result.rows() == [("AREA_BLANK_CATEGORY", 1), ("AREA_NO_SUBDIVISION", 2)]

def test_storm_day_dockets_are_flagged():
    from measures import add_storm_flag

    dockets = pl.DataFrame(
        {
            "subdivision": ["HINGNA", "HINGNA", "KATOL", "HINGNA"],
            "logged_at": [
                datetime(2026, 7, 10, 0, 5),
                datetime(2026, 7, 10, 23, 55),
                datetime(2026, 7, 10, 12, 0),
                datetime(2026, 7, 11, 12, 0),
            ],
        }
    )
    storm_days = pl.DataFrame(
        {"STORM_DATE": [datetime(2026, 7, 10).date()], "SUBDIVISION": ["HINGNA"]}
    )
    result = add_storm_flag(dockets, storm_days)
    assert result["storm_day"].to_list() == [True, True, False, False]
    