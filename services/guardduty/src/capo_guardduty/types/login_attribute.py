"""Generated from Smithy shape ``com.amazonaws.guardduty#LoginAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class LoginAttribute(TypedDict, closed=True):
    user: NotRequired["capo_guardduty.types.string.String"]
    """<p>Indicates the user name which attempted to log in.</p>"""
    application: NotRequired["capo_guardduty.types.string.String"]
    """<p>Indicates the application name used to attempt log in.</p>"""
    failed_login_attempts: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Represents the sum of failed (unsuccessful) login attempts made to establish a connection to the database instance.</p>"""
    successful_login_attempts: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>Represents the sum of successful connections (a correct combination of login attributes) made to the database instance by the actor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoginAttribute:
    out: LoginAttribute = {}  # type: ignore[typeddict-item]
    if data.get("user") is not None:
        out["user"] = data["user"]
    if data.get("application") is not None:
        out["application"] = data["application"]
    if data.get("failedLoginAttempts") is not None:
        out["failed_login_attempts"] = data["failedLoginAttempts"]
    if data.get("successfulLoginAttempts") is not None:
        out["successful_login_attempts"] = data["successfulLoginAttempts"]
    return out
