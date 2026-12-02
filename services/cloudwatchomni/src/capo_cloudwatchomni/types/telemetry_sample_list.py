"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TelemetrySampleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.telemetry_sample

TelemetrySampleList: TypeAlias = list[
    "capo_cloudwatchomni.types.telemetry_sample.TelemetrySample"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TelemetrySampleList) -> list:
    import capo_cloudwatchomni.types.telemetry_sample

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.telemetry_sample.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TelemetrySampleList:
    import capo_cloudwatchomni.types.telemetry_sample

    out: TelemetrySampleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.telemetry_sample.deserialize_cbor(item))
    return out
