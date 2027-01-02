"""Generated from Smithy shape ``com.amazonaws.securitylake#CreateSubscriberNotificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.safe_string


class CreateSubscriberNotificationResponse(TypedDict, closed=True):
    subscriber_endpoint: NotRequired["capo_securitylake.types.safe_string.SafeString"]
    """<p>The subscriber endpoint to which exception messages are posted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSubscriberNotificationResponse:
    out: CreateSubscriberNotificationResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriberEndpoint") is not None:
        out["subscriber_endpoint"] = data["subscriberEndpoint"]
    return out
