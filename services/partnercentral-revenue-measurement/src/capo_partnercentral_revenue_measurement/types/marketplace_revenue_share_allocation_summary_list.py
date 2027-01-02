"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#MarketplaceRevenueShareAllocationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_summary

MarketplaceRevenueShareAllocationSummaryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_summary.MarketplaceRevenueShareAllocationSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MarketplaceRevenueShareAllocationSummaryList:
    import capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_summary

    out: MarketplaceRevenueShareAllocationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.marketplace_revenue_share_allocation_summary._deserialize_cbor(
                item
            )
        )
    return out
