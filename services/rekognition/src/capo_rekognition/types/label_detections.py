"""Generated from Smithy shape ``com.amazonaws.rekognition#LabelDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.label_detection

LabelDetections: TypeAlias = list[
    "capo_rekognition.types.label_detection.LabelDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelDetections:
    import capo_rekognition.types.label_detection

    out: LabelDetections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.label_detection._deserialize_aws_json_1_1(item)
        )
    return out
