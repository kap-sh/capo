"""Generated from Smithy shape ``com.amazonaws.securitylake#GetSubscriberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.uuid


class GetSubscriberRequest(TypedDict, closed=True):
    subscriber_id: "capo_securitylake.types.uuid.UUID"
    """<p>A value created by Amazon Security Lake that uniquely identifies your <code>GetSubscriber</code> API request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSubscriberRequest) -> dict:
    out: dict = {}
    return out
