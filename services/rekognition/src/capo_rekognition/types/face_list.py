"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.face

FaceList: TypeAlias = list["capo_rekognition.types.face.Face"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaceList:
    import capo_rekognition.types.face

    out: FaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.face._deserialize_aws_json_1_1(item))
    return out
