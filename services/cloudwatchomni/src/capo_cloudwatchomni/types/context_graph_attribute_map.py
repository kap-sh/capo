"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ContextGraphAttributeMap``."""

from typing import TypeAlias

ContextGraphAttributeMap: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: dict) -> ContextGraphAttributeMap:
    out: ContextGraphAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
