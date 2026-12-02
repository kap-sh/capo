"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloSortField``."""

from typing import Literal, TypeAlias, cast

"""The field ListOmniSlos sorts by."""
SloSortField: TypeAlias = Literal[
    "NAME",
    "STATE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloSortField) -> str:
    return value


def deserialize_cbor(data: str) -> SloSortField:
    return cast(SloSortField, data)
