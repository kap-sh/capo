"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LabelCountMap``."""

from typing import TypeAlias

LabelCountMap: TypeAlias = dict["str", "int"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LabelCountMap:
    out: LabelCountMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
