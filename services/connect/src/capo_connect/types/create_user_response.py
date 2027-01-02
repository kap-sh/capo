"""Generated from Smithy shape ``com.amazonaws.connect#CreateUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.user_id


class CreateUserResponse(TypedDict, closed=True):
    user_id: NotRequired["capo_connect.types.user_id.UserId"]
    """<p>The identifier of the user account.</p>"""
    user_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the user account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateUserResponse:
    out: CreateUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    if data.get("UserArn") is not None:
        out["user_arn"] = data["UserArn"]
    return out
