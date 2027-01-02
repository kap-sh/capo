"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#SortOrder``."""

from typing import Literal, TypeAlias

SortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SortOrder) -> str:
    return value
