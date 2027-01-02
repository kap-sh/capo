"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsSubscriptionRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standards_subscription_request

StandardsSubscriptionRequests: TypeAlias = list[
    "capo_securityhub.types.standards_subscription_request.StandardsSubscriptionRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StandardsSubscriptionRequests) -> list:
    import capo_securityhub.types.standards_subscription_request

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.standards_subscription_request._serialize_json(item)
        )
    return out
