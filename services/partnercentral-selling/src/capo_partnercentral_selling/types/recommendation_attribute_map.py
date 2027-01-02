"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#RecommendationAttributeMap``."""

from typing import TypeAlias

RecommendationAttributeMap: TypeAlias = dict["str", "str"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RecommendationAttributeMap:
    out: RecommendationAttributeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
