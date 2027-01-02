"""Generated from Smithy shape ``com.amazonaws.rekognition#Landmarks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.landmark

Landmarks: TypeAlias = list["capo_rekognition.types.landmark.Landmark"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Landmarks:
    import capo_rekognition.types.landmark

    out: Landmarks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.landmark._deserialize_aws_json_1_1(item))
    return out
