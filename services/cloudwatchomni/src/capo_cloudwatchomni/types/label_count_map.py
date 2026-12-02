"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LabelCountMap``."""

from typing import TypeAlias

LabelCountMap: TypeAlias = dict["str", "int"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(input_to_serialize: LabelCountMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_cbor(data: dict) -> LabelCountMap:
    out: LabelCountMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
