"""Generated from Smithy shape ``com.amazonaws.lakeformation#QueryParameterMap``."""

from typing import TypeAlias

QueryParameterMap: TypeAlias = dict["str", "str"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: QueryParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
