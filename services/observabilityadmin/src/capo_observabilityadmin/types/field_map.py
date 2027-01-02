"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#FieldMap``."""

from typing import TypeAlias

FieldMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FieldMap:
    out: FieldMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
