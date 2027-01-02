"""Generated from Smithy shape ``com.amazonaws.glue#CustomProperties``."""

from typing import TypeAlias

CustomProperties: TypeAlias = dict["str", "str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomProperties:
    out: CustomProperties = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
