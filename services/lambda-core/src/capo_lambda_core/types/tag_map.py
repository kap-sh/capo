"""Generated from Smithy shape ``com.amazonaws.lambdacore#TagMap``."""

from typing import TypeAlias

TagMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
