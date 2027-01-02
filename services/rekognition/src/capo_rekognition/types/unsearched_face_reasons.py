"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsearchedFaceReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.unsearched_face_reason

UnsearchedFaceReasons: TypeAlias = list[
    "capo_rekognition.types.unsearched_face_reason.UnsearchedFaceReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnsearchedFaceReasons:
    import capo_rekognition.types.unsearched_face_reason

    out: UnsearchedFaceReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.unsearched_face_reason._deserialize_aws_json_1_1(
                item
            )
        )
    return out
