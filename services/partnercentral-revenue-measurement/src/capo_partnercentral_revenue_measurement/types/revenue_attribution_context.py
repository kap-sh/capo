"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#RevenueAttributionContext``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.context_key
    import capo_partnercentral_revenue_measurement.types.context_value

RevenueAttributionContext: TypeAlias = dict[
    "capo_partnercentral_revenue_measurement.types.context_key.ContextKey",
    "capo_partnercentral_revenue_measurement.types.context_value.ContextValue",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: RevenueAttributionContext) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> RevenueAttributionContext:
    out: RevenueAttributionContext = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
