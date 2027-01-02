"""Generated from Smithy shape ``com.amazonaws.groundstation#SignatureMap``."""

from typing import TypeAlias

SignatureMap: TypeAlias = dict["str", "bool"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SignatureMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
