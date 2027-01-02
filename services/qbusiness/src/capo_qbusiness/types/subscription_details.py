"""Generated from Smithy shape ``com.amazonaws.qbusiness#SubscriptionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.subscription_type


class SubscriptionDetails(TypedDict, closed=True):
    type: NotRequired["capo_qbusiness.types.subscription_type.SubscriptionType"]
    """<p> The type of an Amazon Q Business subscription. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubscriptionDetails:
    out: SubscriptionDetails = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_qbusiness.types.subscription_type

        out["type"] = capo_qbusiness.types.subscription_type._deserialize_json(
            data["type"]
        )
    return out
