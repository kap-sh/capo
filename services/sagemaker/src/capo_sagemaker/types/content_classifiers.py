"""Generated from Smithy shape ``com.amazonaws.sagemaker#ContentClassifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.content_classifier

ContentClassifiers: TypeAlias = list[
    "capo_sagemaker.types.content_classifier.ContentClassifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContentClassifiers) -> list:
    import capo_sagemaker.types.content_classifier

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.content_classifier._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ContentClassifiers:
    import capo_sagemaker.types.content_classifier

    out: ContentClassifiers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.content_classifier._deserialize_aws_json_1_1(item)
        )
    return out
