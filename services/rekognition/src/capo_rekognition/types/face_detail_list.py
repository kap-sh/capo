"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.face_detail

FaceDetailList: TypeAlias = list["capo_rekognition.types.face_detail.FaceDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaceDetailList:
    import capo_rekognition.types.face_detail

    out: FaceDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.face_detail._deserialize_aws_json_1_1(item))
    return out
