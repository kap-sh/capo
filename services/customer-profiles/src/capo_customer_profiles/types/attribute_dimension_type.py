"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AttributeDimensionType``."""

from typing import Literal, TypeAlias, cast

AttributeDimensionType: TypeAlias = Literal[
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
    "LIST_CONTAINS",
    "LIST_CONTAINS_ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeDimensionType) -> str:
    return value


def _deserialize_json(data: str) -> AttributeDimensionType:
    return cast(AttributeDimensionType, data)
