"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RequestParamsMap``."""

from typing import TypeAlias

RequestParamsMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RequestParamsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> RequestParamsMap:
    out: RequestParamsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
