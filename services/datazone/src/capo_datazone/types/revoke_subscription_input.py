"""Generated from Smithy shape ``com.amazonaws.datazone#RevokeSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.subscription_id


class RevokeSubscriptionInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain where you want to revoke a subscription.</p>"""
    identifier: "capo_datazone.types.subscription_id.SubscriptionId"
    """<p>The identifier of the revoked subscription.</p>"""
    retain_permissions: NotRequired["bool"]
    """<p>Specifies whether permissions are retained when the subscription is revoked.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RevokeSubscriptionInput) -> dict:
    out: dict = {}
    if "retain_permissions" in value:
        out["retainPermissions"] = value["retain_permissions"]
    return out
