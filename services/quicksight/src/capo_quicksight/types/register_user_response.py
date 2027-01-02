"""Generated from Smithy shape ``com.amazonaws.quicksight#RegisterUserResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.user


class RegisterUserResponse(TypedDict, closed=True):
    user: NotRequired["capo_quicksight.types.user.User"]
    """<p>The user's user name.</p>"""
    user_invitation_url: NotRequired["capo_quicksight.types.string.String"]
    """<p>The URL the user visits to complete registration and provide a password. This is returned only for users with an identity type of <code>QUICKSIGHT</code>.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterUserResponse:
    out: RegisterUserResponse = {}  # type: ignore[typeddict-item]
    if data.get("User") is not None:
        import capo_quicksight.types.user

        out["user"] = capo_quicksight.types.user._deserialize_json(data["User"])
    if data.get("UserInvitationUrl") is not None:
        out["user_invitation_url"] = data["UserInvitationUrl"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
