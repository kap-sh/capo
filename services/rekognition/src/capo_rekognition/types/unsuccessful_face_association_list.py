"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsuccessful_face_association

UnsuccessfulFaceAssociationList: TypeAlias = list[
    "capo_rekognition.types.unsuccessful_face_association.UnsuccessfulFaceAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsuccessfulFaceAssociationList:
    import capo_rekognition.types.unsuccessful_face_association

    out: UnsuccessfulFaceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsuccessful_face_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
