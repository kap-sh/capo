"""Generated from Smithy shape ``com.amazonaws.bedrockagent#CustomSourceType``."""

from typing import Literal, TypeAlias

CustomSourceType: TypeAlias = Literal[
    "IN_LINE",
    "S3_LOCATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomSourceType) -> str:
    return value
