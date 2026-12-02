"""Generated from Smithy shape ``com.amazonaws.appmonetization#RevenueSummaryDimension``."""

from typing import Literal, TypeAlias, cast

"""Dimensions GetAppRevenueSummary can group and filter by."""
RevenueSummaryDimension: TypeAlias = Literal["PLAN",]


# --- restJson1 ser/de ---
def serialize_json(value: RevenueSummaryDimension) -> str:
    return value


def deserialize_json(data: str) -> RevenueSummaryDimension:
    return cast(RevenueSummaryDimension, data)
