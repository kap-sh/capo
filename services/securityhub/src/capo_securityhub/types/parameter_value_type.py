"""Generated from Smithy shape ``com.amazonaws.securityhub#ParameterValueType``."""

from typing import Literal, TypeAlias, cast

ParameterValueType: TypeAlias = Literal[
    "DEFAULT",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterValueType) -> str:
    return value


def _deserialize_json(data: str) -> ParameterValueType:
    return cast(ParameterValueType, data)
