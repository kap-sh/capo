"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetadataAttributeMap``."""

from typing import TypeAlias

MetadataAttributeMap: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> MetadataAttributeMap:
    out: MetadataAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
