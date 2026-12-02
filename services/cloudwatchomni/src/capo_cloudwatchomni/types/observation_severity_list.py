"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationSeverityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_severity

ObservationSeverityList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_severity.ObservationSeverity"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationSeverityList) -> list:
    import capo_cloudwatchomni.types.observation_severity

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation_severity.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ObservationSeverityList:
    import capo_cloudwatchomni.types.observation_severity

    out: ObservationSeverityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.observation_severity.deserialize_cbor(item)
        )
    return out
