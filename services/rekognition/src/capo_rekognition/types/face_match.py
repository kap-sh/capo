"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face
    import capo_rekognition.types.percent


class FaceMatch(TypedDict, closed=True):
    similarity: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Confidence in the match of this face with the input face.</p>"""
    face: NotRequired["capo_rekognition.types.face.Face"]
    """<p>Describes the face properties such as the bounding box, face ID, image ID of the source image, and external image ID that you assigned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FaceMatch:
    out: FaceMatch = {}  # type: ignore[typeddict-item]
    if data.get("Similarity") is not None:
        out["similarity"] = float(data["Similarity"])
    if data.get("Face") is not None:
        import capo_rekognition.types.face

        out["face"] = capo_rekognition.types.face._deserialize_aws_json_1_1(
            data["Face"]
        )
    return out
