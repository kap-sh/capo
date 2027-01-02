"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceAssociationReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsuccessful_face_association_reason

UnsuccessfulFaceAssociationReasons: TypeAlias = list[
    "capo_rekognition.types.unsuccessful_face_association_reason.UnsuccessfulFaceAssociationReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsuccessfulFaceAssociationReasons:
    import capo_rekognition.types.unsuccessful_face_association_reason

    out: UnsuccessfulFaceAssociationReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsuccessful_face_association_reason._deserialize_aws_json_1_1(
                item
            )
        )
    return out
