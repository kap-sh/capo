"""Generated from Smithy shape ``com.amazonaws.eks#DeleteEksAnywhereSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.eks_anywhere_subscription


class DeleteEksAnywhereSubscriptionResponse(TypedDict, closed=True):
    subscription: NotRequired[
        "capo_eks.types.eks_anywhere_subscription.EksAnywhereSubscription"
    ]
    """<p>The full description of the subscription to be deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteEksAnywhereSubscriptionResponse:
    out: DeleteEksAnywhereSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscription") is not None:
        import capo_eks.types.eks_anywhere_subscription

        out["subscription"] = (
            capo_eks.types.eks_anywhere_subscription._deserialize_json(
                data["subscription"]
            )
        )
    return out
