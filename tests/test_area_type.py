import polars as pl

from measures import add_area_type


def test_add_area_type():
    dockets = pl.DataFrame(
        {
            "cons_cat": ["RES", "RES", "AG", "RES", "COM", None, "RES", "AG"],
            "subdivision": [
                "BUTIBORI",
                "SITABULDI",
                "SITABULDI",
                "HINGNA",
                "KAMPTEE",
                "KATOL",
                None,
                None,
            ],
        }
    )
    result = add_area_type(dockets)
    assert result["area_type"].to_list() == [
        "rural",  # Butibori is rural
        "urban",  # Sitabuldi is urban
        "rural",  # agricultural consumers are rural wherever they are
        "rural",  # Hingna is rural
        "rural",  # Kamptee is rural
        "urban",  # blank consumer category in an urban subdivision
        "urban",  # no subdivision and not agricultural: urban for now, to confirm
        "rural",  # agricultural consumer with no subdivision
    ]