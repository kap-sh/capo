"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DeleteEmailIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.identity


class DeleteEmailIdentityRequest(TypedDict, closed=True):
    email_identity: "capo_pinpoint_email.types.identity.Identity"
    """<p>The identity (that is, the email address or domain) that you want to delete from your Amazon Pinpoint account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteEmailIdentityRequest) -> dict:
    out: dict = {}
    return out
