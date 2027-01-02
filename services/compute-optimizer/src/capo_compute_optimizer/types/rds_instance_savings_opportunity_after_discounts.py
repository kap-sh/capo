"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSInstanceSavingsOpportunityAfterDiscounts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.rds_instance_estimated_monthly_savings
    import capo_compute_optimizer.types.savings_opportunity_percentage


class RDSInstanceSavingsOpportunityAfterDiscounts(TypedDict, closed=True):
    savings_opportunity_percentage: "capo_compute_optimizer.types.savings_opportunity_percentage.SavingsOpportunityPercentage"
    """<p> The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s DB instance recommendations. This includes any applicable Savings Plans discounts. </p>"""
    estimated_monthly_savings: NotRequired[
        "capo_compute_optimizer.types.rds_instance_estimated_monthly_savings.RDSInstanceEstimatedMonthlySavings"
    ]
    """<p> The estimated monthly savings possible by adopting Compute Optimizer’s DB instance recommendations. This includes any applicable Savings Plans discounts. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> RDSInstanceSavingsOpportunityAfterDiscounts:
    out: RDSInstanceSavingsOpportunityAfterDiscounts = {}  # type: ignore[typeddict-item]
    if data.get("savingsOpportunityPercentage") is not None:
        out["savings_opportunity_percentage"] = float(
            data["savingsOpportunityPercentage"]
        )
    else:
        out["savings_opportunity_percentage"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer.types.rds_instance_estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer.types.rds_instance_estimated_monthly_savings._deserialize_aws_json_1_0(
                data["estimatedMonthlySavings"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RDSInstanceSavingsOpportunityAfterDiscounts:
    out: RDSInstanceSavingsOpportunityAfterDiscounts = {}  # type: ignore[typeddict-item]
    if data.get("savingsOpportunityPercentage") is not None:
        out["savings_opportunity_percentage"] = float(
            data["savingsOpportunityPercentage"]
        )
    else:
        out["savings_opportunity_percentage"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer.types.rds_instance_estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer.types.rds_instance_estimated_monthly_savings._deserialize_cbor(
                data["estimatedMonthlySavings"]
            )
        )
    return out
