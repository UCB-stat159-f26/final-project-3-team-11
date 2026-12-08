"""
Reusable functions for the preparation and temporal
analysis of Berkeley Police Department datasets.
"""

import pandas as pd

def parse_timestamp(values, date_format, utc=False):
    """
    Convert timestamp strings into standardized local
    datetime values.

    Parameters
    ----------
    values : pandas.Series
        Series containing timestamp strings.
    date_format : str
        Expected format of the timestamp strings.
    utc : bool, optional
        Whether the timestamps represent UTC time.
        Defaults to False.

    Returns
    -------
    pandas.Series
        Parsed local datetime values without timezone
        information. Invalid timestamps are represented
        as NaT.
    """

    timestamps = pd.to_datetime(
        values,
        format=date_format,
        errors="coerce",
        utc=utc
    )

    if utc:
        timestamps = (
            timestamps.dt.tz_convert("America/Los_Angeles")
            .dt.tz_localize(None)
        )

    return timestamps