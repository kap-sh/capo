"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.face_record

FaceRecordList: TypeAlias = list["capo_rekognition.types.face_record.FaceRecord"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaceRecordList:
    import capo_rekognition.types.face_record

    out: FaceRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.face_record._deserialize_aws_json_1_1(item))
    return out
