"""Generated from Smithy shape ``com.amazonaws.mturk#ReviewPolicyLevel``."""

from typing import Literal, TypeAlias

ReviewPolicyLevel: TypeAlias = Literal[
    "Assignment",
    "HIT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReviewPolicyLevel) -> str:
    return value
