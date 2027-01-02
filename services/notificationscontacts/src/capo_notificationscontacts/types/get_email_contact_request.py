"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#GetEmailContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_notificationscontacts.types.email_contact_arn


class GetEmailContactRequest(TypedDict, closed=True):
    arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn"
    """<p>The Amazon Resource Name (ARN) of the email contact to get.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEmailContactRequest) -> dict:
    out: dict = {}
    return out
