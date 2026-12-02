"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_id

ObservationIdList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_id.ObservationId"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ObservationIdList:
    return [item for item in data if item is not None]
