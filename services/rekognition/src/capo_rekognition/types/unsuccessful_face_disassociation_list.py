"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceDisassociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsuccessful_face_disassociation

UnsuccessfulFaceDisassociationList: TypeAlias = list[
    "capo_rekognition.types.unsuccessful_face_disassociation.UnsuccessfulFaceDisassociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsuccessfulFaceDisassociationList:
    import capo_rekognition.types.unsuccessful_face_disassociation

    out: UnsuccessfulFaceDisassociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsuccessful_face_disassociation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
