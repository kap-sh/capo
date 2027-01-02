"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloSortField``."""

from typing import Literal, TypeAlias

"""The field ListOmniSlos sorts by."""
SloSortField: TypeAlias = Literal[
    "NAME",
    "STATE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloSortField) -> str:
    return value
