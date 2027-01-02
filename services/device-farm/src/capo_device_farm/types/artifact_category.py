"""Generated from Smithy shape ``com.amazonaws.devicefarm#ArtifactCategory``."""

from typing import Literal, TypeAlias

ArtifactCategory: TypeAlias = Literal[
    "SCREENSHOT",
    "FILE",
    "LOG",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArtifactCategory) -> str:
    return value
