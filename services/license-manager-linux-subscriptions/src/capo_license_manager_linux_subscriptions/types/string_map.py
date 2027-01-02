"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#StringMap``."""

from typing import TypeAlias

StringMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringMap:
    out: StringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
