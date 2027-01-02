"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#SortOrder``."""

from typing import Literal, TypeAlias

"""A sort direction."""
SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortOrder) -> str:
    return value
