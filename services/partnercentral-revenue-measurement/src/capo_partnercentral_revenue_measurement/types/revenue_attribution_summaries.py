"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueAttributionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.attribution_summary

RevenueAttributionSummaries: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.attribution_summary.AttributionSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RevenueAttributionSummaries:
    import capo_partnercentral_revenue_measurement.types.attribution_summary

    out: RevenueAttributionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.attribution_summary._deserialize_cbor(
                item
            )
        )
    return out
