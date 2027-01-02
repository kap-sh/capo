"""Generated from Smithy shape ``com.amazonaws.sagemaker#IncludedData``."""

from typing import Literal, TypeAlias

IncludedData: TypeAlias = Literal[
    "AllData",
    "MetadataOnly",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IncludedData) -> str:
    return value
