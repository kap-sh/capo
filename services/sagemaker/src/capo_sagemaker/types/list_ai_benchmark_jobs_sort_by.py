"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIBenchmarkJobsSortBy``."""

from typing import Literal, TypeAlias

ListAIBenchmarkJobsSortBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAIBenchmarkJobsSortBy) -> str:
    return value
