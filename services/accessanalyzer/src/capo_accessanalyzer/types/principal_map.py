"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#PrincipalMap``."""

from typing import TypeAlias

PrincipalMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> PrincipalMap:
    out: PrincipalMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
