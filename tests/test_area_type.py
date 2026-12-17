import polars as pl

from measures import add_area_type


def test_add_area_type():
    # (cons_cat, subdivision, expected area_type, expected reason)
    cases = [
        ("RES", "BUTIBORI", "rural", None),
        ("RES", "SITABULDI", "urban", None),
        ("AG", "SITABULDI", "rural", None),
        ("RES", "HINGNA", "rural", None),
        ("COM", "KAMPTEE", "rural", None),
        (None, "KATOL", None, "AREA_BLANK_CATEGORY"),
        ("RES", None, None, "AREA_NO_SUBDIVISION"),
        ("AG", None, "rural", None),
        (None, None, None, "AREA_NO_SUBDIVISION"),
    ]
    dockets = pl.DataFrame(
        {
            "cons_cat": [case[0] for case in cases],
            "subdivision": [case[1] for case in cases],
        }
    )
    result = add_area_type(dockets)
    assert result["area_type"].to_list() == [case[2] for case in cases]
    assert result["area_reason"].to_list() == [case[3] for case in cases]