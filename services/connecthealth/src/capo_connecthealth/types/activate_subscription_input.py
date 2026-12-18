"""Generated from Smithy shape ``com.amazonaws.connecthealth#ActivateSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.domain_id
    import capo_connecthealth.types.subscription_id


class ActivateSubscriptionInput(TypedDict, closed=True):
    domain_id: "capo_connecthealth.types.domain_id.DomainId"
    """<p>The unique identifier of the parent Domain.</p>"""
    subscription_id: "capo_connecthealth.types.subscription_id.SubscriptionId"
    """<p>The unique identifier of the Subscription.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ActivateSubscriptionInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ActivateSubscriptionInput:
    out: ActivateSubscriptionInput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("subscriptionId") is not None:
        out["subscription_id"] = data["subscriptionId"]
    else:
        out["subscription_id"] = ""
    return out
