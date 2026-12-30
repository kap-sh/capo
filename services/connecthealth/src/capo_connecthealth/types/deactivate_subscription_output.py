"""Generated from Smithy shape ``com.amazonaws.connecthealth#DeactivateSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.subscription_description


class DeactivateSubscriptionOutput(TypedDict, closed=True):
    subscription: NotRequired[
        "capo_connecthealth.types.subscription_description.SubscriptionDescription"
    ]
    """<p/>"""


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> DeactivateSubscriptionOutput:
    out: DeactivateSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_connecthealth.types.subscription_description

        out["subscription"] = (
            capo_connecthealth.types.subscription_description.deserialize_json(
                data["subscription"]
            )
        )
    return out
