"""Generated from Smithy shape ``com.amazonaws.rekognition#CompareFacesMatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.compare_faces_match

CompareFacesMatchList: TypeAlias = list[
    "capo_rekognition.types.compare_faces_match.CompareFacesMatch"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CompareFacesMatchList:
    import capo_rekognition.types.compare_faces_match

    out: CompareFacesMatchList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rekognition.types.compare_faces_match._deserialize_aws_json_1_1(item)
        )
    return out
