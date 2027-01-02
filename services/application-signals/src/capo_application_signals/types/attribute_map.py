"""Generated from Smithy shape ``com.amazonaws.applicationsignals#AttributeMap``."""

from typing import TypeAlias

AttributeMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttributeMap:
    out: AttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
