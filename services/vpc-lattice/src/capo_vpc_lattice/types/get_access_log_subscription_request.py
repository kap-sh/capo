"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetAccessLogSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.access_log_subscription_identifier


class GetAccessLogSubscriptionRequest(TypedDict, closed=True):
    access_log_subscription_identifier: "capo_vpc_lattice.types.access_log_subscription_identifier.AccessLogSubscriptionIdentifier"
    """<p>The ID or ARN of the access log subscription.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAccessLogSubscriptionRequest) -> dict:
    out: dict = {}
    return out
