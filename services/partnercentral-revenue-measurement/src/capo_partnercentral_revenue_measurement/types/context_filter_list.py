"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ContextFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.context_filter

ContextFilterList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.context_filter.ContextFilter"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ContextFilterList) -> list:
    import capo_partnercentral_revenue_measurement.types.context_filter

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_revenue_measurement.types.context_filter.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> ContextFilterList:
    import capo_partnercentral_revenue_measurement.types.context_filter

    out: ContextFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_revenue_measurement.types.context_filter.deserialize_cbor(
                item
            )
        )
    return out
