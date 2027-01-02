"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionSummaryDimension``."""

from typing import Literal, TypeAlias, cast

"""Dimensions GetAppSubscriptionSummary can group and filter by."""
SubscriptionSummaryDimension: TypeAlias = Literal[
    "STATUS",
    "PLAN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionSummaryDimension) -> str:
    return value


def _deserialize_json(data: str) -> SubscriptionSummaryDimension:
    return cast(SubscriptionSummaryDimension, data)
