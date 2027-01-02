"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterComparisonOperator``."""

from typing import Literal, TypeAlias, cast

IntentFilterComparisonOperator: TypeAlias = Literal[
    "INCLUSIVE",
    "EXCLUSIVE",
    "CONTAINS",
    "GREATER_THAN",
    "LESS_THAN",
    "GREATER_THAN_OR_EQUAL",
    "LESS_THAN_OR_EQUAL",
    "EQUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterComparisonOperator) -> str:
    return value


def _deserialize_json(data: str) -> IntentFilterComparisonOperator:
    return cast(IntentFilterComparisonOperator, data)
