"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#TagMapOutput``."""

from typing import TypeAlias

TagMapOutput: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TagMapOutput:
    out: TagMapOutput = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
