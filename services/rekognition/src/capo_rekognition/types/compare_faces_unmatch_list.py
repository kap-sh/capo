"""Generated from Smithy shape ``com.amazonaws.rekognition#CompareFacesUnmatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.compared_face

CompareFacesUnmatchList: TypeAlias = list[
    "capo_rekognition.types.compared_face.ComparedFace"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CompareFacesUnmatchList:
    import capo_rekognition.types.compared_face

    out: CompareFacesUnmatchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.compared_face._deserialize_aws_json_1_1(item))
    return out
