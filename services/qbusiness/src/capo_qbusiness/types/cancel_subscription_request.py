"""Generated from Smithy shape ``com.amazonaws.qbusiness#CancelSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.subscription_id


class CancelSubscriptionRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application for which the subscription is being cancelled.</p>"""
    subscription_id: "capo_qbusiness.types.subscription_id.SubscriptionId"
    """<p>The identifier of the Amazon Q Business subscription being cancelled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelSubscriptionRequest) -> dict:
    out: dict = {}
    return out
