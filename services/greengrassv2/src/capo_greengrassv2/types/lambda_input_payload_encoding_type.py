"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaInputPayloadEncodingType``."""

from typing import Literal, TypeAlias

LambdaInputPayloadEncodingType: TypeAlias = Literal[
    "json",
    "binary",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaInputPayloadEncodingType) -> str:
    return value
