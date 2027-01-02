"""Generated from Smithy shape ``com.amazonaws.rekognition#SearchFacesByImageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.face_match_list
    import capo_rekognition.types.percent
    import capo_rekognition.types.string


class SearchFacesByImageResponse(TypedDict, closed=True):
    searched_face_bounding_box: NotRequired[
        "capo_rekognition.types.bounding_box.BoundingBox"
    ]
    """<p>The bounding box around the face in the input image that Amazon Rekognition used for the search.</p>"""
    searched_face_confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The level of confidence that the <code>searchedFaceBoundingBox</code>, contains a face.</p>"""
    face_matches: NotRequired["capo_rekognition.types.face_match_list.FaceMatchList"]
    """<p>An array of faces that match the input face, along with the confidence in the match.</p>"""
    face_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>Version number of the face detection model associated with the input collection (<code>CollectionId</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchFacesByImageResponse:
    out: SearchFacesByImageResponse = {}  # type: ignore[typeddict-item]
    if data.get("SearchedFaceBoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["searched_face_bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["SearchedFaceBoundingBox"]
            )
        )
    if data.get("SearchedFaceConfidence") is not None:
        out["searched_face_confidence"] = float(data["SearchedFaceConfidence"])
    if data.get("FaceMatches") is not None:
        import capo_rekognition.types.face_match_list

        out["face_matches"] = (
            capo_rekognition.types.face_match_list._deserialize_aws_json_1_1(
                data["FaceMatches"]
            )
        )
    if data.get("FaceModelVersion") is not None:
        out["face_model_version"] = data["FaceModelVersion"]
    return out
