"""Generated from Smithy shape ``com.amazonaws.sagemaker#CrossAccountFilterOption``."""

from typing import Literal, TypeAlias

CrossAccountFilterOption: TypeAlias = Literal[
    "SameAccount",
    "CrossAccount",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CrossAccountFilterOption) -> str:
    return value
