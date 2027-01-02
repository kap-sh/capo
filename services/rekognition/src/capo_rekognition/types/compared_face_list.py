"""Generated from Smithy shape ``com.amazonaws.rekognition#ComparedFaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.compared_face

ComparedFaceList: TypeAlias = list["capo_rekognition.types.compared_face.ComparedFace"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComparedFaceList:
    import capo_rekognition.types.compared_face

    out: ComparedFaceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.compared_face._deserialize_aws_json_1_1(item))
    return out
