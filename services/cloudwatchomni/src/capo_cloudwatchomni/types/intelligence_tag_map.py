"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceTagMap``."""

from typing import TypeAlias

IntelligenceTagMap: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> IntelligenceTagMap:
    out: IntelligenceTagMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
