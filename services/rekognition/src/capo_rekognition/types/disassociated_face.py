"""Generated from Smithy shape ``com.amazonaws.rekognition#DisassociatedFace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face_id


class DisassociatedFace(TypedDict, closed=True):
    face_id: NotRequired["capo_rekognition.types.face_id.FaceId"]
    """<p>Unique identifier assigned to the face.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociatedFace:
    out: DisassociatedFace = {}  # type: ignore[typeddict-item]
    if data.get("FaceId") is not None:
        out["face_id"] = data["FaceId"]
    return out
