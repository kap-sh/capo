"""Generated from Smithy shape ``com.amazonaws.securitylake#DeleteSubscriberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.uuid


class DeleteSubscriberRequest(TypedDict, closed=True):
    subscriber_id: "capo_securitylake.types.uuid.UUID"
    """<p>A value created by Security Lake that uniquely identifies your <code>DeleteSubscriber</code> API request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSubscriberRequest) -> dict:
    out: dict = {}
    return out
