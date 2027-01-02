"""Generated from Smithy shape ``com.amazonaws.rekognition#CelebrityRecognitionSortBy``."""

from typing import Literal, TypeAlias

CelebrityRecognitionSortBy: TypeAlias = Literal[
    "ID",
    "TIMESTAMP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CelebrityRecognitionSortBy) -> str:
    return value
