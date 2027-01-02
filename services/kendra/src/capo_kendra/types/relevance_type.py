"""Generated from Smithy shape ``com.amazonaws.kendra#RelevanceType``."""

from typing import Literal, TypeAlias

RelevanceType: TypeAlias = Literal[
    "RELEVANT",
    "NOT_RELEVANT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RelevanceType) -> str:
    return value
