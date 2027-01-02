"""Generated from Smithy shape ``com.amazonaws.rekognition#PersonTrackingSortBy``."""

from typing import Literal, TypeAlias

PersonTrackingSortBy: TypeAlias = Literal[
    "INDEX",
    "TIMESTAMP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PersonTrackingSortBy) -> str:
    return value
