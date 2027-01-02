"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortExperimentsBy``."""

from typing import Literal, TypeAlias

SortExperimentsBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortExperimentsBy) -> str:
    return value
