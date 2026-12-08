"""
Unit tests for the reusable data preparation and
temporal analysis functions.
"""

import pandas as pd
import pytest

from functions import (
    parse_timestamp,
    unique_events,
    add_time_features,
    filter_date_range,
    aggregate_counts
)


def test_parse_timestamp_local():
    values = pd.Series([
        "01/01/2024 08:30",
        "01/02/2024 14:45"
    ])

    result = parse_timestamp(
        values,
        "%m/%d/%Y %H:%M"
    )

    assert result.iloc[0] == pd.Timestamp("2024-01-01 08:30")
    assert result.iloc[1] == pd.Timestamp("2024-01-02 14:45")


def test_parse_timestamp_utc():
    values = pd.Series([
        "2026/12/05 13:31:03+00",
        "2025/07/01 12:00:00+00"
    ])

    result = parse_timestamp(
        values,
        "%Y/%m/%d %H:%M:%S%z",
        utc=True
    )

    assert result.iloc[0] == pd.Timestamp("2026-12-05 05:31:03")
    assert result.iloc[1] == pd.Timestamp("2025-07-01 05:00:00")


def test_parse_timestamp_invalid():
    values = pd.Series([
        "01/01/2024 08:30",
        "invalid",
        None
    ])

    result = parse_timestamp(
        values,
        "%m/%d/%Y %H:%M"
    )

    assert pd.notna(result.iloc[0])
    assert pd.isna(result.iloc[1])
    assert pd.isna(result.iloc[2])


def test_unique_events():
    df = pd.DataFrame({
        "event_id": [1, 1, 2, 3, 3],
        "person": [1, 2, 1, 1, 2]
    })

    result = unique_events(df, "event_id")

    assert len(result) == 3
    assert result["event_id"].tolist() == [1, 2, 3]
    assert result["person"].tolist() == [1, 1, 1]
    assert len(df) == 5


def test_unique_events_missing_id():
    df = pd.DataFrame({
        "event_id": [1, None, 3]
    })

    with pytest.raises(ValueError):
        unique_events(df, "event_id")


def test_add_time_features():
    df = pd.DataFrame({
        "timestamp": pd.to_datetime([
            "2024-01-01 08:30",
            "2024-01-06 14:45",
            "2024-01-07 20:15"
        ])
    })

    result = add_time_features(df, "timestamp")

    assert result["hour"].tolist() == [8, 14, 20]

    assert result["weekday"].tolist() == [
        "Monday", "Saturday", "Sunday"
    ]

    assert result["month"].tolist() == [1, 1, 1]
    assert result["year"].tolist() == [2024, 2024, 2024]

    assert result["is_weekend"].tolist() == [
        False, True, True
    ]

    assert result["date"].tolist() == [
        pd.Timestamp("2024-01-01"),
        pd.Timestamp("2024-01-06"),
        pd.Timestamp("2024-01-07")
    ]

    assert df.columns.tolist() == ["timestamp"]


def test_filter_date_range():
    df = pd.DataFrame({
        "timestamp": pd.to_datetime([
            "2023-12-31 23:59",
            "2024-01-01 00:00",
            "2024-01-15 12:00",
            "2024-01-31 23:59",
            "2024-02-01 00:00"
        ])
    })

    result = filter_date_range(
        df,
        "timestamp",
        "2024-01-01",
        "2024-01-31"
    )

    assert len(result) == 3

    assert result["timestamp"].tolist() == [
        pd.Timestamp("2024-01-01 00:00"),
        pd.Timestamp("2024-01-15 12:00"),
        pd.Timestamp("2024-01-31 23:59")
    ]

    assert len(df) == 5


def test_filter_date_range_invalid():
    df = pd.DataFrame({
        "timestamp": pd.to_datetime(["2024-01-01"])
    })

    with pytest.raises(ValueError):
        filter_date_range(
            df,
            "timestamp",
            "2024-02-01",
            "2024-01-01"
        )


def test_aggregate_counts_single_column():
    df = pd.DataFrame({
        "hour": [8, 8, 9, 9, 9]
    })

    result = aggregate_counts(df, "hour")

    expected = pd.DataFrame({
        "hour": [8, 9],
        "count": [2, 3]
    })

    pd.testing.assert_frame_equal(result, expected)


def test_aggregate_counts_multiple_columns():
    df = pd.DataFrame({
        "weekday": [
            "Monday", "Monday", "Monday",
            "Tuesday", "Tuesday"
        ],
        "hour": [8, 8, 9, 8, 9]
    })

    result = aggregate_counts(
        df,
        ["weekday", "hour"]
    )

    expected = pd.DataFrame({
        "weekday": [
            "Monday", "Monday",
            "Tuesday", "Tuesday"
        ],
        "hour": [8, 9, 8, 9],
        "count": [2, 1, 1, 1]
    })

    pd.testing.assert_frame_equal(result, expected)