"""Generated from Smithy shape ``com.amazonaws.securitylake#GetSubscriberRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.uuid


class GetSubscriberRequest(TypedDict, closed=True):
    subscriber_id: "capo_securitylake.types.uuid.UUID"
    """<p>A value created by Amazon Security Lake that uniquely identifies your <code>GetSubscriber</code> API request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSubscriberRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSubscriberRequest:
    out: GetSubscriberRequest = {}  # type: ignore[typeddict-item]
    if data.get("subscriberId") is not None:
        out["subscriber_id"] = data["subscriberId"]
    else:
        out["subscriber_id"] = ""
    return out
