"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaEventSourceType``."""

from typing import Literal, TypeAlias

LambdaEventSourceType: TypeAlias = Literal[
    "PUB_SUB",
    "IOT_CORE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaEventSourceType) -> str:
    return value
