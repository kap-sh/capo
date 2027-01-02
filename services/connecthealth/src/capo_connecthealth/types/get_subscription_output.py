"""Generated from Smithy shape ``com.amazonaws.connecthealth#GetSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.subscription_description


class GetSubscriptionOutput(TypedDict, closed=True):
    subscription: NotRequired[
        "capo_connecthealth.types.subscription_description.SubscriptionDescription"
    ]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSubscriptionOutput:
    out: GetSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_connecthealth.types.subscription_description

        out["subscription"] = (
            capo_connecthealth.types.subscription_description._deserialize_json(
                data["subscription"]
            )
        )
    return out
