"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloSortOrder``."""

from typing import Literal, TypeAlias, cast

"""The order ListOmniSlos sorts in."""
SloSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloSortOrder) -> str:
    return value


def deserialize_cbor(data: str) -> SloSortOrder:
    return cast(SloSortOrder, data)
