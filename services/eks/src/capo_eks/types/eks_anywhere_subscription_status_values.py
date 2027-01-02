"""Generated from Smithy shape ``com.amazonaws.eks#EksAnywhereSubscriptionStatusValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.eks_anywhere_subscription_status

EksAnywhereSubscriptionStatusValues: TypeAlias = list[
    "capo_eks.types.eks_anywhere_subscription_status.EksAnywhereSubscriptionStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksAnywhereSubscriptionStatusValues) -> list:
    import capo_eks.types.eks_anywhere_subscription_status

    out: list = []
    for item in value:
        out.append(
            capo_eks.types.eks_anywhere_subscription_status._serialize_json(item)
        )
    return out
