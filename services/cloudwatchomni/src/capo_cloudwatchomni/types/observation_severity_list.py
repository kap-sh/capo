"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationSeverityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_severity

ObservationSeverityList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_severity.ObservationSeverity"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ObservationSeverityList) -> list:
    import capo_cloudwatchomni.types.observation_severity

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation_severity._serialize_cbor(item))
    return out
