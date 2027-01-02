"""Generated from Smithy shape ``com.amazonaws.eks#EksAnywhereSubscriptionTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.eks_anywhere_subscription_term_unit
    import capo_eks.types.integer


class EksAnywhereSubscriptionTerm(TypedDict, closed=True):
    duration: "capo_eks.types.integer.Integer"
    """<p>The duration of the subscription term. Valid values are 12 and 36, indicating a 12 month or 36 month subscription.</p>"""
    unit: NotRequired[
        "capo_eks.types.eks_anywhere_subscription_term_unit.EksAnywhereSubscriptionTermUnit"
    ]
    """<p>The term unit of the subscription. Valid value is <code>MONTHS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksAnywhereSubscriptionTerm) -> dict:
    out: dict = {}
    out["duration"] = value.get("duration", 0)
    if "unit" in value:
        import capo_eks.types.eks_anywhere_subscription_term_unit

        out["unit"] = (
            capo_eks.types.eks_anywhere_subscription_term_unit._serialize_json(
                value["unit"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EksAnywhereSubscriptionTerm:
    out: EksAnywhereSubscriptionTerm = {}  # type: ignore[typeddict-item]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    else:
        out["duration"] = 0
    if data.get("unit") is not None:
        import capo_eks.types.eks_anywhere_subscription_term_unit

        out["unit"] = (
            capo_eks.types.eks_anywhere_subscription_term_unit._deserialize_json(
                data["unit"]
            )
        )
    return out
