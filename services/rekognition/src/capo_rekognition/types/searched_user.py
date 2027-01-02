"""Generated from Smithy shape ``com.amazonaws.rekognition#SearchedUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.user_id


class SearchedUser(TypedDict, closed=True):
    user_id: NotRequired["capo_rekognition.types.user_id.UserId"]
    """<p> A provided ID for the UserID. Unique within the collection. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchedUser:
    out: SearchedUser = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    return out
