"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#Context``."""

from typing import TypeAlias

Context: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Context:
    out: Context = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
