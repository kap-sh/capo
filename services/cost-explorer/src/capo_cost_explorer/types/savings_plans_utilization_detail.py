"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansUtilizationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.attributes
    import capo_cost_explorer.types.savings_plan_arn
    import capo_cost_explorer.types.savings_plans_amortized_commitment
    import capo_cost_explorer.types.savings_plans_savings
    import capo_cost_explorer.types.savings_plans_utilization


class SavingsPlansUtilizationDetail(TypedDict, closed=True):
    savings_plan_arn: NotRequired[
        "capo_cost_explorer.types.savings_plan_arn.SavingsPlanArn"
    ]
    """<p>The unique Amazon Resource Name (ARN) for a particular Savings Plan.</p>"""
    attributes: NotRequired["capo_cost_explorer.types.attributes.Attributes"]
    """<p>The attribute that applies to a specific <code>Dimension</code>.</p>"""
    utilization: NotRequired[
        "capo_cost_explorer.types.savings_plans_utilization.SavingsPlansUtilization"
    ]
    """<p>A ratio of your effectiveness of using existing Savings Plans to apply to workloads that are Savings Plans eligible.</p>"""
    savings: NotRequired[
        "capo_cost_explorer.types.savings_plans_savings.SavingsPlansSavings"
    ]
    """<p>The amount saved by using existing Savings Plans. Savings returns both net savings from savings plans and also the <code>onDemandCostEquivalent</code> of the Savings Plans when considering the utilization rate.</p>"""
    amortized_commitment: NotRequired[
        "capo_cost_explorer.types.savings_plans_amortized_commitment.SavingsPlansAmortizedCommitment"
    ]
    """<p>The total amortized commitment for a Savings Plans. Includes the sum of the upfront and recurring Savings Plans fees.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansUtilizationDetail:
    out: SavingsPlansUtilizationDetail = {}  # type: ignore[typeddict-item]
    if data.get("SavingsPlanArn") is not None:
        out["savings_plan_arn"] = data["SavingsPlanArn"]
    if data.get("Attributes") is not None:
        import capo_cost_explorer.types.attributes

        out["attributes"] = (
            capo_cost_explorer.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    if data.get("Utilization") is not None:
        import capo_cost_explorer.types.savings_plans_utilization

        out["utilization"] = (
            capo_cost_explorer.types.savings_plans_utilization._deserialize_aws_json_1_1(
                data["Utilization"]
            )
        )
    if data.get("Savings") is not None:
        import capo_cost_explorer.types.savings_plans_savings

        out["savings"] = (
            capo_cost_explorer.types.savings_plans_savings._deserialize_aws_json_1_1(
                data["Savings"]
            )
        )
    if data.get("AmortizedCommitment") is not None:
        import capo_cost_explorer.types.savings_plans_amortized_commitment

        out["amortized_commitment"] = (
            capo_cost_explorer.types.savings_plans_amortized_commitment._deserialize_aws_json_1_1(
                data["AmortizedCommitment"]
            )
        )
    return out
