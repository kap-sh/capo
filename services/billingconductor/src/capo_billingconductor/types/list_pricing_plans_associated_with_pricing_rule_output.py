"""Generated from Smithy shape ``com.amazonaws.billingconductor#ListPricingPlansAssociatedWithPricingRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.billing_period
    import capo_billingconductor.types.pricing_plan_arns
    import capo_billingconductor.types.pricing_rule_arn
    import capo_billingconductor.types.token


class ListPricingPlansAssociatedWithPricingRuleOutput(TypedDict, closed=True):
    billing_period: NotRequired[
        "capo_billingconductor.types.billing_period.BillingPeriod"
    ]
    """<p> The pricing plan billing period for which associations will be listed. </p>"""
    pricing_rule_arn: NotRequired[
        "capo_billingconductor.types.pricing_rule_arn.PricingRuleArn"
    ]
    """<p> The pricing rule Amazon Resource Name (ARN) for which associations will be listed. </p>"""
    pricing_plan_arns: NotRequired[
        "capo_billingconductor.types.pricing_plan_arns.PricingPlanArns"
    ]
    """<p> The list containing pricing plans that are associated with the requested pricing rule. </p>"""
    next_token: NotRequired["capo_billingconductor.types.token.Token"]
    """<p> The pagination token to be used on subsequent calls. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPricingPlansAssociatedWithPricingRuleOutput:
    out: ListPricingPlansAssociatedWithPricingRuleOutput = {}  # type: ignore[typeddict-item]
    if data.get("BillingPeriod") is not None:
        out["billing_period"] = data["BillingPeriod"]
    if data.get("PricingRuleArn") is not None:
        out["pricing_rule_arn"] = data["PricingRuleArn"]
    if data.get("PricingPlanArns") is not None:
        import capo_billingconductor.types.pricing_plan_arns

        out["pricing_plan_arns"] = (
            capo_billingconductor.types.pricing_plan_arns._deserialize_json(
                data["PricingPlanArns"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
