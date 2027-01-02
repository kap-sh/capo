"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceDeletionReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsuccessful_face_deletion_reason

UnsuccessfulFaceDeletionReasons: TypeAlias = list[
    "capo_rekognition.types.unsuccessful_face_deletion_reason.UnsuccessfulFaceDeletionReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsuccessfulFaceDeletionReasons:
    import capo_rekognition.types.unsuccessful_face_deletion_reason

    out: UnsuccessfulFaceDeletionReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsuccessful_face_deletion_reason._deserialize_aws_json_1_1(
                item
            )
        )
    return out
