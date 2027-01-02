"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContentClassifier``."""

from typing import Literal, TypeAlias, cast

ContentClassifier: TypeAlias = Literal[
    "FreeOfPersonallyIdentifiableInformation",
    "FreeOfAdultContent",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContentClassifier) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ContentClassifier:
    return cast(ContentClassifier, data)
