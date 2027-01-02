"""Generated from Smithy shape ``com.amazonaws.healthlake#StringMap``."""

from typing import TypeAlias

StringMap: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: StringMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
