"""Generated from Smithy shape ``com.amazonaws.rekognition#UserFaceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.face_id

UserFaceIdList: TypeAlias = list["capo_rekognition.types.face_id.FaceId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UserFaceIdList) -> list:
    return list(value)
