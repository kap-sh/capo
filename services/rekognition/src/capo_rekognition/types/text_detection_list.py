"""Generated from Smithy shape ``com.amazonaws.rekognition#TextDetectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.text_detection

TextDetectionList: TypeAlias = list[
    "capo_rekognition.types.text_detection.TextDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TextDetectionList:
    import capo_rekognition.types.text_detection

    out: TextDetectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.text_detection._deserialize_aws_json_1_1(item)
        )
    return out
