"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceServiceNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.service_name

IntelligenceServiceNameList: TypeAlias = list[
    "capo_cloudwatchomni.types.service_name.ServiceName"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceServiceNameList) -> list:
    return list(value)
