"""Generated from Smithy shape ``com.amazonaws.datazone#GetSubscriptionRequestDetailsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.subscription_request_id


class GetSubscriptionRequestDetailsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which to get the subscription request details.</p>"""
    identifier: "capo_datazone.types.subscription_request_id.SubscriptionRequestId"
    """<p>The identifier of the subscription request the details of which to get.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSubscriptionRequestDetailsInput) -> dict:
    out: dict = {}
    return out
