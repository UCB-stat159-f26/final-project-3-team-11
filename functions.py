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


def unique_events(df, id_col):
    """
    Retain one record for each unique event identifier.

    This function assumes that repeated identifiers have
    already been checked for consistency in relevant
    event-level variables.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing event records.
    id_col : str
        Name of the column containing event identifiers.

    Returns
    -------
    pandas.DataFrame
        Copy of the dataset containing the first record
        for each unique event identifier.
    """

    if df[id_col].isna().any():
        raise ValueError("Event identifiers contain missing values.")

    return df.drop_duplicates(
        subset=id_col,
        keep="first"
    ).copy()