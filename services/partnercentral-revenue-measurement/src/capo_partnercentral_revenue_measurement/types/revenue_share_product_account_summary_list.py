"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareProductAccountSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary

RevenueShareProductAccountSummaryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary.RevenueShareProductAccountSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RevenueShareProductAccountSummaryList:
    import capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary

    out: RevenueShareProductAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.revenue_share_product_account_summary._deserialize_cbor(
                item
            )
        )
    return out
