"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#Attributes``."""

from typing import TypeAlias

Attributes: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Attributes:
    out: Attributes = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
