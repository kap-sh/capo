"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ContextFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.context_filter

ContextFilterList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.context_filter.ContextFilter"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContextFilterList) -> list:
    import capo_partnercentral_revenue_measurement.types.context_filter

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.context_filter._serialize_cbor(
                item
            )
        )
    return out
