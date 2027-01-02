"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceAttributes``."""

from typing import Literal, TypeAlias

FaceAttributes: TypeAlias = Literal[
    "DEFAULT",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FaceAttributes) -> str:
    return value
