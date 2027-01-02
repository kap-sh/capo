"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationTargetMetadata``."""

from typing import TypeAlias

IntelligenceNotificationTargetMetadata: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: IntelligenceNotificationTargetMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_cbor(data: dict) -> IntelligenceNotificationTargetMetadata:
    out: IntelligenceNotificationTargetMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
