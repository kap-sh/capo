"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchEnableStandardsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.standards_subscription_requests


class BatchEnableStandardsRequest(TypedDict, closed=True):
    standards_subscription_requests: NotRequired[
        "capo_securityhub.types.standards_subscription_requests.StandardsSubscriptionRequests"
    ]
    """<p>The list of standards checks to enable.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchEnableStandardsRequest) -> dict:
    out: dict = {}
    if "standards_subscription_requests" in value:
        import capo_securityhub.types.standards_subscription_requests

        out["StandardsSubscriptionRequests"] = (
            capo_securityhub.types.standards_subscription_requests._serialize_json(
                value["standards_subscription_requests"]
            )
        )
    return out
