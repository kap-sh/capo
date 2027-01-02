"""Generated from Smithy shape ``com.amazonaws.costexplorer#ApproximationDimension``."""

from typing import Literal, TypeAlias

ApproximationDimension: TypeAlias = Literal[
    "SERVICE",
    "RESOURCE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApproximationDimension) -> str:
    return value
