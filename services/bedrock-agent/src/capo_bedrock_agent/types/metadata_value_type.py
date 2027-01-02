"""Generated from Smithy shape ``com.amazonaws.bedrockagent#MetadataValueType``."""

from typing import Literal, TypeAlias

MetadataValueType: TypeAlias = Literal[
    "BOOLEAN",
    "NUMBER",
    "STRING",
    "STRING_LIST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataValueType) -> str:
    return value
