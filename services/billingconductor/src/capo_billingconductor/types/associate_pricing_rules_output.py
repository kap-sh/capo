"""Generated from Smithy shape ``com.amazonaws.billingconductor#AssociatePricingRulesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_plan_arn


class AssociatePricingRulesOutput(TypedDict, closed=True):
    arn: NotRequired["capo_billingconductor.types.pricing_plan_arn.PricingPlanArn"]
    """<p> The <code>PricingPlanArn</code> that the <code>PricingRuleArns</code> are associated with. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatePricingRulesOutput:
    out: AssociatePricingRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
