"""Generated from Smithy shape ``com.amazonaws.qbusiness#Subscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.subscription_arn
    import capo_qbusiness.types.subscription_details
    import capo_qbusiness.types.subscription_id
    import capo_qbusiness.types.subscription_principal


class Subscription(TypedDict, closed=True):
    subscription_id: NotRequired["capo_qbusiness.types.subscription_id.SubscriptionId"]
    """<p>The identifier of the Amazon Q Business subscription to be updated.</p>"""
    subscription_arn: NotRequired[
        "capo_qbusiness.types.subscription_arn.SubscriptionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Amazon Q Business subscription that was updated.</p>"""
    principal: NotRequired[
        "capo_qbusiness.types.subscription_principal.SubscriptionPrincipal"
    ]
    """<p>The IAM Identity Center <code>UserId</code> or <code>GroupId</code> of a user or group in the IAM Identity Center instance connected to the Amazon Q Business application.</p>"""
    current_subscription: NotRequired[
        "capo_qbusiness.types.subscription_details.SubscriptionDetails"
    ]
    """<p>The type of your current Amazon Q Business subscription.</p>"""
    next_subscription: NotRequired[
        "capo_qbusiness.types.subscription_details.SubscriptionDetails"
    ]
    """<p>The type of the Amazon Q Business subscription for the next month.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Subscription:
    out: Subscription = {}  # type: ignore[typeddict-item]
    if data.get("subscriptionId") is not None:
        out["subscription_id"] = data["subscriptionId"]
    if data.get("subscriptionArn") is not None:
        out["subscription_arn"] = data["subscriptionArn"]
    if data.get("principal") is not None:
        import capo_qbusiness.types.subscription_principal

        out["principal"] = (
            capo_qbusiness.types.subscription_principal._deserialize_json(
                data["principal"]
            )
        )
    if data.get("currentSubscription") is not None:
        import capo_qbusiness.types.subscription_details

        out["current_subscription"] = (
            capo_qbusiness.types.subscription_details._deserialize_json(
                data["currentSubscription"]
            )
        )
    if data.get("nextSubscription") is not None:
        import capo_qbusiness.types.subscription_details

        out["next_subscription"] = (
            capo_qbusiness.types.subscription_details._deserialize_json(
                data["nextSubscription"]
            )
        )
    return out
