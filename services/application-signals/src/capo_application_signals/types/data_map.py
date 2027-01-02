"""Generated from Smithy shape ``com.amazonaws.applicationsignals#DataMap``."""

from typing import TypeAlias

DataMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataMap:
    out: DataMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
