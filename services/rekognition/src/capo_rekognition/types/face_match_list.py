"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceMatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.face_match

FaceMatchList: TypeAlias = list["capo_rekognition.types.face_match.FaceMatch"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaceMatchList:
    import capo_rekognition.types.face_match

    out: FaceMatchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.face_match._deserialize_aws_json_1_1(item))
    return out
