"""Generated from Smithy shape ``com.amazonaws.datazone#TypesSearchScope``."""

from typing import Literal, TypeAlias

TypesSearchScope: TypeAlias = Literal[
    "ASSET_TYPE",
    "FORM_TYPE",
    "LINEAGE_NODE_TYPE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TypesSearchScope) -> str:
    return value
