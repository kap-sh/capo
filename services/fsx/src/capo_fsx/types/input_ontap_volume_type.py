"""Generated from Smithy shape ``com.amazonaws.fsx#InputOntapVolumeType``."""

from typing import Literal, TypeAlias

InputOntapVolumeType: TypeAlias = Literal[
    "RW",
    "DP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputOntapVolumeType) -> str:
    return value
