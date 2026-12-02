"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ContextFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.context_value

ContextFilterValueList: TypeAlias = list[
    "capo_partnercentral_revenue_measurement.types.context_value.ContextValue"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ContextFilterValueList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ContextFilterValueList:
    return [item for item in data if item is not None]
