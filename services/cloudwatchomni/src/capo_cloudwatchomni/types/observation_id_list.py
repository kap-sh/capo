"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_id

ObservationIdList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_id.ObservationId"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationIdList) -> list:
    return list(value)
