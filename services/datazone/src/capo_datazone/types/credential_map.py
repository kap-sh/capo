"""Generated from Smithy shape ``com.amazonaws.datazone#CredentialMap``."""

from typing import TypeAlias

CredentialMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CredentialMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
