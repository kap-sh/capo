"""Generated from Smithy shape ``com.amazonaws.rekognition#FaceRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face
    import capo_rekognition.types.face_detail


class FaceRecord(TypedDict, closed=True):
    face: NotRequired["capo_rekognition.types.face.Face"]
    """<p>Describes the face properties such as the bounding box, face ID, image ID of the input image, and external image ID that you assigned. </p>"""
    face_detail: NotRequired["capo_rekognition.types.face_detail.FaceDetail"]
    """<p>Structure containing attributes of the face that the algorithm detected.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FaceRecord:
    out: FaceRecord = {}  # type: ignore[typeddict-item]
    if data.get("Face") is not None:
        import capo_rekognition.types.face

        out["face"] = capo_rekognition.types.face._deserialize_aws_json_1_1(
            data["Face"]
        )
    if data.get("FaceDetail") is not None:
        import capo_rekognition.types.face_detail

        out["face_detail"] = (
            capo_rekognition.types.face_detail._deserialize_aws_json_1_1(
                data["FaceDetail"]
            )
        )
    return out
