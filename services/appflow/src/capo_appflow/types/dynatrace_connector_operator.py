"""Generated from Smithy shape ``com.amazonaws.appflow#DynatraceConnectorOperator``."""

from typing import Literal, TypeAlias, cast

DynatraceConnectorOperator: TypeAlias = Literal[
    "PROJECTION",
    "BETWEEN",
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
def _serialize_json(value: DynatraceConnectorOperator) -> str:
    return value


def _deserialize_json(data: str) -> DynatraceConnectorOperator:
    return cast(DynatraceConnectorOperator, data)
