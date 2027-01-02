"""Generated from Smithy shape ``com.amazonaws.neptunedata#DocumentValuedMap``."""

from typing import TypeAlias

DocumentValuedMap: TypeAlias = dict["str", "object"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentValuedMap:
    out: DocumentValuedMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
