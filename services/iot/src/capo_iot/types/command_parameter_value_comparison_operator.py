"""Generated from Smithy shape ``com.amazonaws.iot#CommandParameterValueComparisonOperator``."""

from typing import Literal, TypeAlias, cast

CommandParameterValueComparisonOperator: TypeAlias = Literal[
    "EQUALS",
    "NOT_EQUALS",
    "LESS_THAN",
    "LESS_THAN_EQUALS",
    "GREATER_THAN",
    "GREATER_THAN_EQUALS",
    "IN_SET",
    "NOT_IN_SET",
    "IN_RANGE",
    "NOT_IN_RANGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommandParameterValueComparisonOperator) -> str:
    return value


def _deserialize_json(data: str) -> CommandParameterValueComparisonOperator:
    return cast(CommandParameterValueComparisonOperator, data)
