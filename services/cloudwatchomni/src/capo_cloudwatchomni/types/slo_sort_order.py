"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloSortOrder``."""

from typing import Literal, TypeAlias

"""The order ListOmniSlos sorts in."""
SloSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloSortOrder) -> str:
    return value
