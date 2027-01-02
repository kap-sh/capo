"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationProperties``."""

from typing import TypeAlias

OperationProperties: TypeAlias = dict["str", "str | None"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OperationProperties:
    out: OperationProperties = {}
    for key, value in data.items():
        out[key] = value
    return out
