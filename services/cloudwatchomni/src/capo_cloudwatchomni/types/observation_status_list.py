"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_status

ObservationStatusList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_status.ObservationStatus"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationStatusList) -> list:
    import capo_cloudwatchomni.types.observation_status

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation_status._serialize_cbor(item))
    return out
