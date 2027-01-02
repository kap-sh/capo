"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueAttributionAllocationSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary

RevenueAttributionAllocationSummaryList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary.RevenueAttributionAllocationSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RevenueAttributionAllocationSummaryList:
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary

    out: RevenueAttributionAllocationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: RevenueAttributionAllocationSummaryList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary

    return [
        capo_partnercentral_revenue_measurement.types.revenue_attribution_allocation_summary._redact_sensitive(
            item
        )
        for item in value
    ]
