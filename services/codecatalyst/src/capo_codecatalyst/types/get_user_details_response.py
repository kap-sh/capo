"""Generated from Smithy shape ``com.amazonaws.codecatalyst#GetUserDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.email_address


class GetUserDetailsResponse(TypedDict, closed=True):
    user_id: NotRequired["str"]
    """<p>The system-generated unique ID of the user.</p>"""
    user_name: NotRequired["str"]
    """<p>The name of the user as displayed in Amazon CodeCatalyst.</p>"""
    display_name: NotRequired["str"]
    """<p>The friendly name displayed for the user in Amazon CodeCatalyst.</p>"""
    primary_email: NotRequired["capo_codecatalyst.types.email_address.EmailAddress"]
    """<p>The email address provided by the user when they signed up.</p>"""
    version: NotRequired["str"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserDetailsResponse:
    out: GetUserDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    if data.get("userName") is not None:
        out["user_name"] = data["userName"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("primaryEmail") is not None:
        import capo_codecatalyst.types.email_address

        out["primary_email"] = capo_codecatalyst.types.email_address._deserialize_json(
            data["primaryEmail"]
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
