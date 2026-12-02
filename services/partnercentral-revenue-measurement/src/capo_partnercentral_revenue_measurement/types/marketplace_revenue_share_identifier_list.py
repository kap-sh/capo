"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier

MarketplaceRevenueShareIdentifierList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_identifier.MarketplaceRevenueShareIdentifier"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MarketplaceRevenueShareIdentifierList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> MarketplaceRevenueShareIdentifierList:
    return [item for item in data if item is not None]
