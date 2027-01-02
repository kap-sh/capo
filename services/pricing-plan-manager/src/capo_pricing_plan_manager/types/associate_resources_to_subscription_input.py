"""Generated from Smithy shape ``com.amazonaws.pricingplanmanager#AssociateResourcesToSubscriptionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pricing_plan_manager.types.idempotency_token
    import capo_pricing_plan_manager.types.resource_arns
    import capo_pricing_plan_manager.types.subscription_arn


class AssociateResourcesToSubscriptionInput(TypedDict, closed=True):
    arn: "capo_pricing_plan_manager.types.subscription_arn.SubscriptionArn"
    """<p>The ARN of the subscription to add resources to.</p>"""
    resource_arns: "capo_pricing_plan_manager.types.resource_arns.ResourceArns"
    """<p>The ARNs of the resources to add to the subscription.</p>"""
    if_match: "str"
    """<p>The <code>ETag</code> value from a previous <code>GetSubscription</code> or <code>ListSubscriptions</code> response.</p>"""
    client_token: NotRequired[
        "capo_pricing_plan_manager.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the request is handled only once.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateResourcesToSubscriptionInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_pricing_plan_manager.types.resource_arns

    out["resourceArns"] = capo_pricing_plan_manager.types.resource_arns._serialize_json(
        value["resource_arns"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
