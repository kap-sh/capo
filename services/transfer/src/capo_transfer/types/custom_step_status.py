"""Generated from Smithy shape ``com.amazonaws.transfer#CustomStepStatus``."""

from typing import Literal, TypeAlias

CustomStepStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAILURE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomStepStatus) -> str:
    return value
