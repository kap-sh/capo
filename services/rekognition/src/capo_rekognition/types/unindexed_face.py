"""Generated from Smithy shape ``com.amazonaws.rekognition#UnindexedFace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face_detail
    import capo_rekognition.types.reasons


class UnindexedFace(TypedDict, closed=True):
    reasons: NotRequired["capo_rekognition.types.reasons.Reasons"]
    """<p>An array of reasons that specify why a face wasn't indexed. </p> <ul> <li> <p>EXTREME_POSE - The face is at a pose that can't be detected. For example, the head is turned too far away from the camera.</p> </li> <li> <p>EXCEEDS_MAX_FACES - The number of faces detected is already higher than that specified by the <code>MaxFaces</code> input parameter for <code>IndexFaces</code>.</p> </li> <li> <p>LOW_BRIGHTNESS - The image is too dark.</p> </li> <li> <p>LOW_SHARPNESS - The image is too blurry.</p> </li> <li> <p>LOW_CONFIDENCE - The face was detected with a low confidence.</p> </li> <li> <p>SMALL_BOUNDING_BOX - The bounding box around the face is too small.</p> </li> </ul>"""
    face_detail: NotRequired["capo_rekognition.types.face_detail.FaceDetail"]
    """<p>The structure that contains attributes of a face that <code>IndexFaces</code>detected, but didn't index. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnindexedFace:
    out: UnindexedFace = {}  # type: ignore[typeddict-item]
    if data.get("Reasons") is not None:
        import capo_rekognition.types.reasons

        out["reasons"] = capo_rekognition.types.reasons._deserialize_aws_json_1_1(
            data["Reasons"]
        )
    if data.get("FaceDetail") is not None:
        import capo_rekognition.types.face_detail

        out["face_detail"] = (
            capo_rekognition.types.face_detail._deserialize_aws_json_1_1(
                data["FaceDetail"]
            )
        )
    return out
