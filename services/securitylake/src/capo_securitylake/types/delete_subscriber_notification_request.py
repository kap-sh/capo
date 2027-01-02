"""Generated from Smithy shape ``com.amazonaws.securitylake#DeleteSubscriberNotificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.uuid


class DeleteSubscriberNotificationRequest(TypedDict, closed=True):
    subscriber_id: "capo_securitylake.types.uuid.UUID"
    """<p>The ID of the Security Lake subscriber account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSubscriberNotificationRequest) -> dict:
    out: dict = {}
    return out
