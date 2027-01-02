"""Generated from Smithy shape ``com.amazonaws.securitylake#GetDataLakeExceptionSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.safe_string
    import capo_securitylake.types.subscription_protocol


class GetDataLakeExceptionSubscriptionResponse(TypedDict, closed=True):
    subscription_protocol: NotRequired[
        "capo_securitylake.types.subscription_protocol.SubscriptionProtocol"
    ]
    """<p>The subscription protocol to which exception notifications are posted.</p>"""
    notification_endpoint: NotRequired["capo_securitylake.types.safe_string.SafeString"]
    """<p>The Amazon Web Services account where you receive exception notifications.</p>"""
    exception_time_to_live: NotRequired["int"]
    """<p>The expiration period and time-to-live (TTL). It is the duration of time until which the exception message remains.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataLakeExceptionSubscriptionResponse:
    out: GetDataLakeExceptionSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriptionProtocol") is not None:
        out["subscription_protocol"] = data["subscriptionProtocol"]
    if data.get("notificationEndpoint") is not None:
        out["notification_endpoint"] = data["notificationEndpoint"]
    if data.get("exceptionTimeToLive") is not None:
        out["exception_time_to_live"] = data["exceptionTimeToLive"]
    return out
