"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#StatusDetails``."""

from typing import TypeAlias

StatusDetails: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> StatusDetails:
    out: StatusDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
