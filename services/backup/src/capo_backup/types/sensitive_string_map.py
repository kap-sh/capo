"""Generated from Smithy shape ``com.amazonaws.backup#SensitiveStringMap``."""

from typing import TypeAlias

SensitiveStringMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SensitiveStringMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SensitiveStringMap:
    out: SensitiveStringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
