"""Generated from Smithy shape ``com.amazonaws.mturk#ReviewableHITStatus``."""

from typing import Literal, TypeAlias

ReviewableHITStatus: TypeAlias = Literal[
    "Reviewable",
    "Reviewing",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReviewableHITStatus) -> str:
    return value
