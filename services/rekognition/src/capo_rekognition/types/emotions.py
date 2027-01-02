"""Generated from Smithy shape ``com.amazonaws.rekognition#Emotions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.emotion

Emotions: TypeAlias = list["capo_rekognition.types.emotion.Emotion"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Emotions:
    import capo_rekognition.types.emotion

    out: Emotions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.emotion._deserialize_aws_json_1_1(item))
    return out
