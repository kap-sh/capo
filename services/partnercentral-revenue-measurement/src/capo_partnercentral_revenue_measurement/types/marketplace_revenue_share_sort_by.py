"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareSortBy``."""

from typing import Literal, TypeAlias

MarketplaceRevenueShareSortBy: TypeAlias = Literal["LastModifiedDate",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MarketplaceRevenueShareSortBy) -> str:
    return value
