"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridSessionArtifactCategory``."""

from typing import Literal, TypeAlias

TestGridSessionArtifactCategory: TypeAlias = Literal[
    "VIDEO",
    "LOG",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TestGridSessionArtifactCategory) -> str:
    return value
