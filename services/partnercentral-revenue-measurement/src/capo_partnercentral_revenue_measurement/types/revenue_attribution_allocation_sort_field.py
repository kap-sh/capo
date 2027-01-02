"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueAttributionAllocationSortField``."""

from typing import Literal, TypeAlias

RevenueAttributionAllocationSortField: TypeAlias = Literal["EffectiveFrom",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueAttributionAllocationSortField) -> str:
    return value
