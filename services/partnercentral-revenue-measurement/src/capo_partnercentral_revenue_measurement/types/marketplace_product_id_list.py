"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceProductIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_product_identifier

MarketplaceProductIdList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_product_identifier.MarketplaceProductIdentifier"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MarketplaceProductIdList) -> list:
    return list(value)
