"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceDeletionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsuccessful_face_deletion

UnsuccessfulFaceDeletionsList: TypeAlias = list[
    "capo_rekognition.types.unsuccessful_face_deletion.UnsuccessfulFaceDeletion"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsuccessfulFaceDeletionsList:
    import capo_rekognition.types.unsuccessful_face_deletion

    out: UnsuccessfulFaceDeletionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsuccessful_face_deletion._deserialize_aws_json_1_1(
                item
            )
        )
    return out
