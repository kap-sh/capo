"""Generated from Smithy shape ``com.amazonaws.eks#EksAnywhereSubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.eks_anywhere_subscription

EksAnywhereSubscriptionList: TypeAlias = list[
    "capo_eks.types.eks_anywhere_subscription.EksAnywhereSubscription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EksAnywhereSubscriptionList:
    import capo_eks.types.eks_anywhere_subscription

    out: EksAnywhereSubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.eks_anywhere_subscription._deserialize_json(item))
    return out
