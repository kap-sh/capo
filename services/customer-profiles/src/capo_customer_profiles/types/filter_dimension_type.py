"""Generated from Smithy shape ``com.amazonaws.customerprofiles#FilterDimensionType``."""

from typing import Literal, TypeAlias, cast

FilterDimensionType: TypeAlias = Literal[
    "INCLUSIVE",
    "EXCLUSIVE",
    "CONTAINS",
    "BEGINS_WITH",
    "ENDS_WITH",
    "BEFORE",
    "AFTER",
    "BETWEEN",
    "NOT_BETWEEN",
    "ON",
    "GREATER_THAN",
    "LESS_THAN",
    "GREATER_THAN_OR_EQUAL",
    "LESS_THAN_OR_EQUAL",
    "EQUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterDimensionType) -> str:
    return value


def _deserialize_json(data: str) -> FilterDimensionType:
    return cast(FilterDimensionType, data)
