"""Generated from Smithy shape ``com.amazonaws.bedrockagent#IncludedData``."""

from typing import Literal, TypeAlias

IncludedData: TypeAlias = Literal[
    "ALL_DATA",
    "METADATA_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IncludedData) -> str:
    return value
