"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

MarketplaceRevenueShareProductEntryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry.MarketplaceRevenueShareProductEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MarketplaceRevenueShareProductEntryList) -> list:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry._serialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: MarketplaceRevenueShareProductEntryList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry

    return [
        capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_entry._redact_sensitive(
            item
        )
        for item in value
    ]
