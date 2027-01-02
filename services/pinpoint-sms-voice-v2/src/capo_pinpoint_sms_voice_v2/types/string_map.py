"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#StringMap``."""

from typing import TypeAlias

StringMap: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StringMap:
    out: StringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
