"""Generated from Smithy shape ``com.amazonaws.sagemaker#Direction``."""

from typing import Literal, TypeAlias

Direction: TypeAlias = Literal[
    "Both",
    "Ascendants",
    "Descendants",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Direction) -> str:
    return value
