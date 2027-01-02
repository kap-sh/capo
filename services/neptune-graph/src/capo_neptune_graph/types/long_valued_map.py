"""Generated from Smithy shape ``com.amazonaws.neptunegraph#LongValuedMap``."""

from typing import TypeAlias

LongValuedMap: TypeAlias = dict["str", "int"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LongValuedMap:
    out: LongValuedMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
