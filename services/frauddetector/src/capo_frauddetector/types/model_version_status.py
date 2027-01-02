"""Generated from Smithy shape ``com.amazonaws.frauddetector#ModelVersionStatus``."""

from typing import Literal, TypeAlias

ModelVersionStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
    "TRAINING_CANCELLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelVersionStatus) -> str:
    return value
