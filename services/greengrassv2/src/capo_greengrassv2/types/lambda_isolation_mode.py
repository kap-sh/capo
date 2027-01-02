"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaIsolationMode``."""

from typing import Literal, TypeAlias

LambdaIsolationMode: TypeAlias = Literal[
    "GreengrassContainer",
    "NoContainer",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaIsolationMode) -> str:
    return value
