"""Generated from Smithy shape ``com.amazonaws.rekognition#ContentClassifier``."""

from typing import Literal, TypeAlias

ContentClassifier: TypeAlias = Literal[
    "FreeOfPersonallyIdentifiableInformation",
    "FreeOfAdultContent",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContentClassifier) -> str:
    return value
