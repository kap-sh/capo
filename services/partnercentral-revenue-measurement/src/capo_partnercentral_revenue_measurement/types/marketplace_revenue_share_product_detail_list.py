"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareProductDetailList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail

MarketplaceRevenueShareProductDetailList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail.MarketplaceRevenueShareProductDetail"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MarketplaceRevenueShareProductDetailList:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail

    out: MarketplaceRevenueShareProductDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: MarketplaceRevenueShareProductDetailList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail

    return [
        capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_product_detail._redact_sensitive(
            item
        )
        for item in value
    ]
