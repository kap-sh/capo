"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#InstancePropertyMap``."""

from typing import TypeAlias

InstancePropertyMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstancePropertyMap:
    out: InstancePropertyMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
