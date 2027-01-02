"""Generated from Smithy shape ``com.amazonaws.sagemaker#PipelineManagedBy``."""

from typing import Literal, TypeAlias

PipelineManagedBy: TypeAlias = Literal[
    "AWS",
    "CUSTOMER",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PipelineManagedBy) -> str:
    return value
