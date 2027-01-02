"""Generated from Smithy shape ``com.amazonaws.billing#PricingPlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billing.types.pricing_plan

PricingPlanList: TypeAlias = list["capo_billing.types.pricing_plan.PricingPlan"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PricingPlanList:
    import capo_billing.types.pricing_plan

    out: PricingPlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_billing.types.pricing_plan._deserialize_aws_json_1_0(item))
    return out
