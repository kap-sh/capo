"""Generated from Smithy shape ``com.amazonaws.rekognition#UnsuccessfulFaceDisassociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face_id
    import capo_rekognition.types.unsuccessful_face_disassociation_reasons
    import capo_rekognition.types.user_id


class UnsuccessfulFaceDisassociation(TypedDict, closed=True):
    face_id: NotRequired["capo_rekognition.types.face_id.FaceId"]
    """<p>A unique identifier assigned to the face. </p>"""
    user_id: NotRequired["capo_rekognition.types.user_id.UserId"]
    """<p>A provided ID for the UserID. Unique within the collection. </p>"""
    reasons: NotRequired[
        "capo_rekognition.types.unsuccessful_face_disassociation_reasons.UnsuccessfulFaceDisassociationReasons"
    ]
    """<p>The reason why the deletion was unsuccessful. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UnsuccessfulFaceDisassociation:
    out: UnsuccessfulFaceDisassociation = {}  # type: ignore[typeddict-item]
    if data.get("FaceId") is not None:
        out["face_id"] = data["FaceId"]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    if data.get("Reasons") is not None:
        import capo_rekognition.types.unsuccessful_face_disassociation_reasons

        out["reasons"] = (
            capo_rekognition.types.unsuccessful_face_disassociation_reasons._deserialize_aws_json_1_1(
                data["Reasons"]
            )
        )
    return out
