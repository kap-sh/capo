"""Generated from Smithy shape ``com.amazonaws.datazone#GraphEntityType``."""

from typing import Literal, TypeAlias

GraphEntityType: TypeAlias = Literal["LINEAGE_NODE",]


# --- restJson1 ser/de ---
def _serialize_json(value: GraphEntityType) -> str:
    return value
