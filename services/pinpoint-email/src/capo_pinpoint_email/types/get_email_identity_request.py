"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetEmailIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.identity


class GetEmailIdentityRequest(TypedDict, closed=True):
    email_identity: "capo_pinpoint_email.types.identity.Identity"
    """<p>The email identity that you want to retrieve details for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEmailIdentityRequest) -> dict:
    out: dict = {}
    return out
