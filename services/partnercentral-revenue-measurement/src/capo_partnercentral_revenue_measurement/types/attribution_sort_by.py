"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#AttributionSortBy``."""

from typing import Literal, TypeAlias

AttributionSortBy: TypeAlias = Literal["LastModifiedDate",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AttributionSortBy) -> str:
    return value
