"""Generated from Smithy shape ``com.amazonaws.entityresolution#RecordAttributeMap``."""

from typing import TypeAlias

RecordAttributeMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RecordAttributeMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
