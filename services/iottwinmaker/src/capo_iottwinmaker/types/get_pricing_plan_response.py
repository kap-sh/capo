"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GetPricingPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iottwinmaker.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iottwinmaker.types.pricing_plan


class GetPricingPlanResponse(TypedDict, closed=True):
    current_pricing_plan: "capo_iottwinmaker.types.pricing_plan.PricingPlan"
    """<p>The chosen pricing plan for the current billing cycle.</p>"""
    pending_pricing_plan: NotRequired[
        "capo_iottwinmaker.types.pricing_plan.PricingPlan"
    ]
    """<p>The pending pricing plan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPricingPlanResponse:
    out: GetPricingPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("currentPricingPlan") is not None:
        import capo_iottwinmaker.types.pricing_plan

        out["current_pricing_plan"] = (
            capo_iottwinmaker.types.pricing_plan._deserialize_json(
                data["currentPricingPlan"]
            )
        )
    else:
        raise DeserializationError(
            "GetPricingPlanResponse.current_pricing_plan required"
        )
    if data.get("pendingPricingPlan") is not None:
        import capo_iottwinmaker.types.pricing_plan

        out["pending_pricing_plan"] = (
            capo_iottwinmaker.types.pricing_plan._deserialize_json(
                data["pendingPricingPlan"]
            )
        )
    return out
