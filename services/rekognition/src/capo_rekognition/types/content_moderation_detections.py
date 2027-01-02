"""Generated from Smithy shape ``com.amazonaws.rekognition#ContentModerationDetections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.content_moderation_detection

ContentModerationDetections: TypeAlias = list[
    "capo_rekognition.types.content_moderation_detection.ContentModerationDetection"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContentModerationDetections:
    import capo_rekognition.types.content_moderation_detection

    out: ContentModerationDetections = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.content_moderation_detection._deserialize_aws_json_1_1(
                item
            )
        )
    return out
