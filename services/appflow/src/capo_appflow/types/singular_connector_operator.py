"""Generated from Smithy shape ``com.amazonaws.appflow#SingularConnectorOperator``."""

from typing import Literal, TypeAlias, cast

SingularConnectorOperator: TypeAlias = Literal[
    "PROJECTION",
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
def _serialize_json(value: SingularConnectorOperator) -> str:
    return value


def _deserialize_json(data: str) -> SingularConnectorOperator:
    return cast(SingularConnectorOperator, data)
