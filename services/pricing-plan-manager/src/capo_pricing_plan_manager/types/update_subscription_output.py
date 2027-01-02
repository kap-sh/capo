"""Generated from Smithy shape ``com.amazonaws.pricingplanmanager#UpdateSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_pricing_plan_manager.errors import DeserializationError

if TYPE_CHECKING:
    import capo_pricing_plan_manager.types.subscription


class UpdateSubscriptionOutput(TypedDict, closed=True):
    subscription: "capo_pricing_plan_manager.types.subscription.Subscription"
    """<p>The details of the updated subscription. For downgrades, the current tier remains unchanged and a <code>scheduledChange</code> indicates the pending change.</p>"""
    e_tag: "str"
    """<p>The updated entity tag for concurrency control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSubscriptionOutput:
    out: UpdateSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_pricing_plan_manager.types.subscription

        out["subscription"] = (
            capo_pricing_plan_manager.types.subscription._deserialize_json(
                data["subscription"]
            )
        )
    else:
        raise DeserializationError("UpdateSubscriptionOutput.subscription required")
    return out
