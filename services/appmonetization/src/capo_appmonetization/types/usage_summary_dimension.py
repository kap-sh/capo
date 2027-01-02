"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSummaryDimension``."""

from typing import Literal, TypeAlias, cast

"""Dimensions GetAppUsageSummary can group and filter by. TIME groups by UTC day."""
UsageSummaryDimension: TypeAlias = Literal[
    "METRIC",
    "USER",
    "TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageSummaryDimension) -> str:
    return value


def _deserialize_json(data: str) -> UsageSummaryDimension:
    return cast(UsageSummaryDimension, data)
