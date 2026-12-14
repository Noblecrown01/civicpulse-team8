"""measures.py: the single place where every measure is calculated.

Every other file (dashboard, report, statement) imports from here.
Each measure is defined once, as agreed with the client (BRD R10).
"""


def _hours_to_close(dockets):
    """Waiting time of each docket in hours: closed time minus logged time.

    A docket that is still open has no closed time, so it gives no value.
    """
    return (dockets["closed_at"] - dockets["logged_at"]).dt.total_seconds() / 3600


def volume(dockets):
    """How many dockets were logged, closed and open, by day, nature and subdivision (R11)."""
    ...


def median_time_to_close(dockets):
    """Middle time to restore supply, in hours: half were restored faster, half slower (R12)."""
    return _hours_to_close(dockets).median()


def p90_time_to_close(dockets):
    """Time in hours within which 9 out of 10 dockets were restored (R12).

    Method (nearest rank): sort the waiting times from shortest to longest and
    take the first one that has at least 90 percent of all waiting times at or
    below it.
    """
    hours = _hours_to_close(dockets).drop_nulls().sort()
    n = len(hours)
    if n == 0:
        return None
    rank = (9 * n + 9) // 10  # 90 percent of n, rounded up
    return hours[rank - 1]


def open_backlog(dockets, as_of_date):
    """Dockets still open at the end of a day, and how old they are (R14)."""
    ...


def share_within_standard(dockets, targets):
    """Share of dockets restored within the time allowed, urban and rural separately (R13, R18)."""
    ...