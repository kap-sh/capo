"""Generated from Smithy shape ``com.amazonaws.rekognition#AssociatedFacesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.associated_face

AssociatedFacesList: TypeAlias = list[
    "capo_rekognition.types.associated_face.AssociatedFace"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssociatedFacesList:
    import capo_rekognition.types.associated_face

    out: AssociatedFacesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.associated_face._deserialize_aws_json_1_1(item)
        )
    return out
