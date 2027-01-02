"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary

MarketplaceRevenueShareProductSummaryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary.MarketplaceRevenueShareProductSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MarketplaceRevenueShareProductSummaryList:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary

    out: MarketplaceRevenueShareProductSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary._deserialize_cbor(
                item
            )
        )
    return out
