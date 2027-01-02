"""Generated from Smithy shape ``com.amazonaws.databrew#ParameterType``."""

from typing import Literal, TypeAlias, cast

ParameterType: TypeAlias = Literal[
    "Datetime",
    "Number",
    "String",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterType) -> str:
    return value


def _deserialize_json(data: str) -> ParameterType:
    return cast(ParameterType, data)
