"""Generated from Smithy shape ``com.amazonaws.rekognition#ModerationLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.moderation_label

ModerationLabels: TypeAlias = list[
    "capo_rekognition.types.moderation_label.ModerationLabel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModerationLabels:
    import capo_rekognition.types.moderation_label

    out: ModerationLabels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.moderation_label._deserialize_aws_json_1_1(item)
        )
    return out
