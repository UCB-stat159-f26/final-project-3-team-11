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


def add_time_features(df, timestamp_col):
    """
    Extract temporal features from a datetime column.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing standardized timestamps.
    timestamp_col : str
        Name of the datetime column.

    Returns
    -------
    pandas.DataFrame
        Copy of the dataset with additional date, hour,
        weekday, month, year, and weekend columns.
    """

    result = df.copy()

    result["date"] = result[timestamp_col].dt.normalize()
    result["hour"] = result[timestamp_col].dt.hour
    result["weekday"] = result[timestamp_col].dt.day_name()
    result["month"] = result[timestamp_col].dt.month
    result["year"] = result[timestamp_col].dt.year
    result["is_weekend"] = (
        result[timestamp_col].dt.dayofweek.astype("Int64") >= 5
    )

    return result


def add_time_features(df, timestamp_col):
    """
    Extract temporal features from a datetime column.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing standardized timestamps.
    timestamp_col : str
        Name of the datetime column.

    Returns
    -------
    pandas.DataFrame
        Copy of the dataset with additional date, hour,
        weekday, month, year, and weekend columns.
    """

    result = df.copy()

    result["date"] = result[timestamp_col].dt.normalize()
    result["hour"] = result[timestamp_col].dt.hour
    result["weekday"] = result[timestamp_col].dt.day_name()
    result["month"] = result[timestamp_col].dt.month
    result["year"] = result[timestamp_col].dt.year
    result["is_weekend"] = (
        result[timestamp_col].dt.dayofweek.astype("Int64") >= 5
    )

    return result


def filter_date_range(df, timestamp_col, start_date, end_date):
    """
    Filter a dataset to a specified inclusive date range.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing standardized timestamps.
    timestamp_col : str
        Name of the datetime column.
    start_date : str
        First date to include in YYYY-MM-DD format.
    end_date : str
        Last date to include in YYYY-MM-DD format.

    Returns
    -------
    pandas.DataFrame
        Copy of records occurring within the specified
        date range, including both boundary dates.
    """

    start = pd.Timestamp(start_date).normalize()
    end = pd.Timestamp(end_date).normalize()

    if start > end:
        raise ValueError("Start date must precede or equal end date.")

    end_exclusive = end + pd.Timedelta(days=1)

    mask = (
        (df[timestamp_col] >= start) &
        (df[timestamp_col] < end_exclusive)
    )

    return df.loc[mask].copy()


def aggregate_counts(df, group_cols):
    """
    Calculate event frequencies by specified grouping
    variables.

    Parameters
    ----------
    df : pandas.DataFrame
        Dataset containing individual event records.
    group_cols : str or list of str
        Column name or list of column names used
        to group the records.

    Returns
    -------
    pandas.DataFrame
        Summary table containing grouping variables
        and the number of events in each observed group.
    """

    counts = (
        df.groupby(group_cols)
        .size()
        .reset_index(name="count")
    )

    return counts