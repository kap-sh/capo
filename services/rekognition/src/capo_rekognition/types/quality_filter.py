"""Generated from Smithy shape ``com.amazonaws.rekognition#QualityFilter``."""

from typing import Literal, TypeAlias

QualityFilter: TypeAlias = Literal[
    "NONE",
    "AUTO",
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QualityFilter) -> str:
    return value
