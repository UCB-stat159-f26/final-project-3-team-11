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