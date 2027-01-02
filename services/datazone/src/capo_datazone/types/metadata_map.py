"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataMap``."""

from typing import TypeAlias

MetadataMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetadataMap:
    out: MetadataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
