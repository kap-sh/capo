"""Generated from Smithy shape ``com.amazonaws.billingconductor#CreatePricingPlanOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_plan_arn


class CreatePricingPlanOutput(TypedDict, closed=True):
    arn: NotRequired["capo_billingconductor.types.pricing_plan_arn.PricingPlanArn"]
    """<p>The Amazon Resource Name (ARN) of the created pricing plan.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePricingPlanOutput:
    out: CreatePricingPlanOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
