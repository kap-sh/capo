"""Generated from Smithy shape ``com.amazonaws.appmonetization#InfraCostSummaryDimension``."""

from typing import Literal, TypeAlias, cast

"""Dimensions GetAppInfraCostSummary can group and filter by. TIME groups by UTC day."""
InfraCostSummaryDimension: TypeAlias = Literal[
    "SERVICE",
    "USER",
    "TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InfraCostSummaryDimension) -> str:
    return value


def _deserialize_json(data: str) -> InfraCostSummaryDimension:
    return cast(InfraCostSummaryDimension, data)
