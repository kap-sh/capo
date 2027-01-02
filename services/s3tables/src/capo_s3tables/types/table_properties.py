"""Generated from Smithy shape ``com.amazonaws.s3tables#TableProperties``."""

from typing import TypeAlias

TableProperties: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TableProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
