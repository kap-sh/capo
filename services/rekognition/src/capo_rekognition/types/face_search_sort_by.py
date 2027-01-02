"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceSearchSortBy``."""

from typing import Literal, TypeAlias

FaceSearchSortBy: TypeAlias = Literal[
    "INDEX",
    "TIMESTAMP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FaceSearchSortBy) -> str:
    return value
