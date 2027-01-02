"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FeaturesMap``."""

from typing import TypeAlias

FeaturesMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FeaturesMap:
    out: FeaturesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
