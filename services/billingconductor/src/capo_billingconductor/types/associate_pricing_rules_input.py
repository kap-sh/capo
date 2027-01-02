"""Generated from Smithy shape ``com.amazonaws.billingconductor#AssociatePricingRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.pricing_plan_arn
    import capo_billingconductor.types.pricing_rule_arns_non_empty_input


class AssociatePricingRulesInput(TypedDict, closed=True):
    arn: "capo_billingconductor.types.pricing_plan_arn.PricingPlanArn"
    """<p> The <code>PricingPlanArn</code> that the <code>PricingRuleArns</code> are associated with. </p>"""
    pricing_rule_arns: "capo_billingconductor.types.pricing_rule_arns_non_empty_input.PricingRuleArnsNonEmptyInput"
    """<p> The <code>PricingRuleArns</code> that are associated with the Pricing Plan. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatePricingRulesInput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_billingconductor.types.pricing_rule_arns_non_empty_input

    out["PricingRuleArns"] = (
        capo_billingconductor.types.pricing_rule_arns_non_empty_input._serialize_json(
            value["pricing_rule_arns"]
        )
    )
    return out
