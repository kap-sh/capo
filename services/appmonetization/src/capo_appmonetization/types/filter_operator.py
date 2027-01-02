"""Generated from Smithy shape ``com.amazonaws.appmonetization#FilterOperator``."""

from typing import Literal, TypeAlias, cast

"""Comparison operator for a metric filter."""
FilterOperator: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
    "IN",
    "NOT_IN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterOperator) -> str:
    return value


def _deserialize_json(data: str) -> FilterOperator:
    return cast(FilterOperator, data)
