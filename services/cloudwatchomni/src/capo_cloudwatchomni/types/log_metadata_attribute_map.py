"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LogMetadataAttributeMap``."""

from typing import TypeAlias

LogMetadataAttributeMap: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogMetadataAttributeMap:
    out: LogMetadataAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
