"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueShareAllocationChangeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.revenue_share_allocation

RevenueShareAllocationChangeList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.revenue_share_allocation.RevenueShareAllocation"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RevenueShareAllocationChangeList) -> list:
    import capo_partnercentral_revenue_measurement.types.revenue_share_allocation

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.revenue_share_allocation._serialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: RevenueShareAllocationChangeList) -> list[Any]:
    import capo_partnercentral_revenue_measurement.types.revenue_share_allocation

    return [
        capo_partnercentral_revenue_measurement.types.revenue_share_allocation._redact_sensitive(
            item
        )
        for item in value
    ]
