"""Generated from Smithy shape ``com.amazonaws.wafv2#Confidence``."""

from typing import Literal, TypeAlias, cast

Confidence: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Confidence) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> Confidence:
    return cast(Confidence, data)
