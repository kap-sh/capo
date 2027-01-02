"""Generated from Smithy shape ``com.amazonaws.appflow#SlackConnectorOperator``."""

from typing import Literal, TypeAlias, cast

SlackConnectorOperator: TypeAlias = Literal[
    "PROJECTION",
    "LESS_THAN",
    "GREATER_THAN",
    "BETWEEN",
    "LESS_THAN_OR_EQUAL_TO",
    "GREATER_THAN_OR_EQUAL_TO",
    "EQUAL_TO",
    "ADDITION",
    "MULTIPLICATION",
    "DIVISION",
    "SUBTRACTION",
    "MASK_ALL",
    "MASK_FIRST_N",
    "MASK_LAST_N",
    "VALIDATE_NON_NULL",
    "VALIDATE_NON_ZERO",
    "VALIDATE_NON_NEGATIVE",
    "VALIDATE_NUMERIC",
    "NO_OP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SlackConnectorOperator) -> str:
    return value


def _deserialize_json(data: str) -> SlackConnectorOperator:
    return cast(SlackConnectorOperator, data)
