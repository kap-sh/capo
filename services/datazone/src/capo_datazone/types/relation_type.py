"""Generated from Smithy shape ``com.amazonaws.datazone#RelationType``."""

from typing import Literal, TypeAlias

RelationType: TypeAlias = Literal["LINEAGE",]


# --- restJson1 ser/de ---
def _serialize_json(value: RelationType) -> str:
    return value
