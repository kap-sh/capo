"""Generated from Smithy shape ``com.amazonaws.wafv2#Confidence``."""

from typing import Literal, TypeAlias, cast

Confidence: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Confidence:
    return cast(Confidence, data)
