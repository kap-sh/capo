"""Generated from Smithy shape ``com.amazonaws.datazone#GetSubscriptionGrantInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.subscription_grant_id


class GetSubscriptionGrantInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the subscription grant exists.</p>"""
    identifier: "capo_datazone.types.subscription_grant_id.SubscriptionGrantId"
    """<p>The ID of the subscription grant.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSubscriptionGrantInput) -> dict:
    out: dict = {}
    return out
