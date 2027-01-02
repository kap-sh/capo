"""Generated from Smithy shape ``com.amazonaws.socialmessaging#Filter``."""

from typing import TypeAlias

Filter: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Filter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
