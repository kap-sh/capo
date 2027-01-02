"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortPipelineExecutionsBy``."""

from typing import Literal, TypeAlias

SortPipelineExecutionsBy: TypeAlias = Literal[
    "CreationTime",
    "PipelineExecutionArn",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortPipelineExecutionsBy) -> str:
    return value
