"""Generated from Smithy shape ``com.amazonaws.socialmessaging#SupportedApp``."""

from typing import TypeAlias

SupportedApp: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SupportedApp) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SupportedApp:
    out: SupportedApp = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
