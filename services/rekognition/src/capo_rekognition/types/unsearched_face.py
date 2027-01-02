"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsearchedFace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face_detail
    import capo_rekognition.types.unsearched_face_reasons


class UnsearchedFace(TypedDict, closed=True):
    face_details: NotRequired["capo_rekognition.types.face_detail.FaceDetail"]
    reasons: NotRequired[
        "capo_rekognition.types.unsearched_face_reasons.UnsearchedFaceReasons"
    ]
    """<p> Reasons why a face wasn't used for Search. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnsearchedFace:
    out: UnsearchedFace = {}  # type: ignore[typeddict-item]
    if data.get("FaceDetails") is not None:
        import capo_rekognition.types.face_detail

        out["face_details"] = (
            capo_rekognition.types.face_detail._deserialize_aws_json_1_1(
                data["FaceDetails"]
            )
        )
    if data.get("Reasons") is not None:
        import capo_rekognition.types.unsearched_face_reasons

        out["reasons"] = (
            capo_rekognition.types.unsearched_face_reasons._deserialize_aws_json_1_1(
                data["Reasons"]
            )
        )
    return out
