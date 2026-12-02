"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

MarketplaceRevenueShareProductEntryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry.MarketplaceRevenueShareProductEntry"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MarketplaceRevenueShareProductEntryList) -> list:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> MarketplaceRevenueShareProductEntryList:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

    out: MarketplaceRevenueShareProductEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry.deserialize_cbor(
                item
            )
        )
    return out


def redact_sensitive(value: MarketplaceRevenueShareProductEntryList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

    return [
        capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry.redact_sensitive(
            item
        )
        for item in value
    ]
