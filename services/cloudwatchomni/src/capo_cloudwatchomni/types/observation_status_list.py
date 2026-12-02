"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_status

ObservationStatusList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_status.ObservationStatus"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationStatusList) -> list:
    import capo_cloudwatchomni.types.observation_status

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation_status.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ObservationStatusList:
    import capo_cloudwatchomni.types.observation_status

    out: ObservationStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.observation_status.deserialize_cbor(item))
    return out
