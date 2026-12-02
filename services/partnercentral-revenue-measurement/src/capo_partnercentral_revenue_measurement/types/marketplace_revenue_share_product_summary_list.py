"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary

MarketplaceRevenueShareProductSummaryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary.MarketplaceRevenueShareProductSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MarketplaceRevenueShareProductSummaryList) -> list:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> MarketplaceRevenueShareProductSummaryList:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary

    out: MarketplaceRevenueShareProductSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_summary.deserialize_cbor(
                item
            )
        )
    return out
