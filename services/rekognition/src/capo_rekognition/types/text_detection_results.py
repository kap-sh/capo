"""Generated from Smithy shape ``com.amazonaws.rekognition#TextDetectionResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.text_detection_result

TextDetectionResults: TypeAlias = list[
    "capo_rekognition.types.text_detection_result.TextDetectionResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TextDetectionResults:
    import capo_rekognition.types.text_detection_result

    out: TextDetectionResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.text_detection_result._deserialize_aws_json_1_1(item)
        )
    return out
