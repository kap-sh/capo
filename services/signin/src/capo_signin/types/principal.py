"""Generated from Smithy shape ``com.amazonaws.signin#Principal``."""

from typing import TypeAlias

Principal: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> Principal:
    out: Principal = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
