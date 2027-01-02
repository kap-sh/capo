"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceMetadataAttributeMap``."""

from typing import TypeAlias

TraceMetadataAttributeMap: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TraceMetadataAttributeMap:
    out: TraceMetadataAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
