"""Generated from Smithy shape ``com.amazonaws.ecr#ArtifactStatusFilter``."""

from typing import Literal, TypeAlias

ArtifactStatusFilter: TypeAlias = Literal[
    "ACTIVE",
    "ARCHIVED",
    "ACTIVATING",
    "ANY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArtifactStatusFilter) -> str:
    return value
