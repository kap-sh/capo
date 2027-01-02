"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#InstanceSavingsOpportunityAfterDiscounts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.instance_estimated_monthly_savings
    import capo_compute_optimizer.types.savings_opportunity_percentage


class InstanceSavingsOpportunityAfterDiscounts(TypedDict, closed=True):
    savings_opportunity_percentage: "capo_compute_optimizer.types.savings_opportunity_percentage.SavingsOpportunityPercentage"
    """<p> The estimated monthly savings possible as a percentage of monthly cost after applying the Savings Plans and Reserved Instances discounts. This saving can be achieved by adopting Compute Optimizer’s EC2 instance recommendations. </p>"""
    estimated_monthly_savings: NotRequired[
        "capo_compute_optimizer.types.instance_estimated_monthly_savings.InstanceEstimatedMonthlySavings"
    ]
    """<p> An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Amazon EC2 instance recommendations. This is based on pricing after applying the Savings Plans and Reserved Instances discounts. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InstanceSavingsOpportunityAfterDiscounts:
    out: InstanceSavingsOpportunityAfterDiscounts = {}  # type: ignore[typeddict-item]
    if data.get("savingsOpportunityPercentage") is not None:
        out["savings_opportunity_percentage"] = float(
            data["savingsOpportunityPercentage"]
        )
    else:
        out["savings_opportunity_percentage"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer.types.instance_estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer.types.instance_estimated_monthly_savings._deserialize_aws_json_1_0(
                data["estimatedMonthlySavings"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InstanceSavingsOpportunityAfterDiscounts:
    out: InstanceSavingsOpportunityAfterDiscounts = {}  # type: ignore[typeddict-item]
    if data.get("savingsOpportunityPercentage") is not None:
        out["savings_opportunity_percentage"] = float(
            data["savingsOpportunityPercentage"]
        )
    else:
        out["savings_opportunity_percentage"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer.types.instance_estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer.types.instance_estimated_monthly_savings._deserialize_cbor(
                data["estimatedMonthlySavings"]
            )
        )
    return out
