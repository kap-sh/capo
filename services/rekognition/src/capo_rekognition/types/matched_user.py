"""Generated from Smithy shape ``com.amazonaws.rekognition#MatchedUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.user_id
    import capo_rekognition.types.user_status


class MatchedUser(TypedDict, closed=True):
    user_id: NotRequired["capo_rekognition.types.user_id.UserId"]
    """<p>A provided ID for the UserID. Unique within the collection.</p>"""
    user_status: NotRequired["capo_rekognition.types.user_status.UserStatus"]
    """<p>The status of the user matched to a provided FaceID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MatchedUser:
    out: MatchedUser = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    if data.get("UserStatus") is not None:
        import capo_rekognition.types.user_status

        out["user_status"] = (
            capo_rekognition.types.user_status._deserialize_aws_json_1_1(
                data["UserStatus"]
            )
        )
    return out
