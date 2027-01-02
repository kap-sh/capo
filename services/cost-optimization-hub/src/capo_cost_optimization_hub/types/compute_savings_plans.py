"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ComputeSavingsPlans``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.compute_savings_plans_configuration
    import capo_cost_optimization_hub.types.savings_plans_cost_calculation


class ComputeSavingsPlans(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_cost_optimization_hub.types.compute_savings_plans_configuration.ComputeSavingsPlansConfiguration"
    ]
    """<p>Configuration details of the Compute Savings Plans to purchase.</p>"""
    cost_calculation: NotRequired[
        "capo_cost_optimization_hub.types.savings_plans_cost_calculation.SavingsPlansCostCalculation"
    ]
    """<p>Cost impact of the Savings Plans purchase recommendation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ComputeSavingsPlans:
    out: ComputeSavingsPlans = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_cost_optimization_hub.types.compute_savings_plans_configuration

        out["configuration"] = (
            capo_cost_optimization_hub.types.compute_savings_plans_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    if data.get("costCalculation") is not None:
        import capo_cost_optimization_hub.types.savings_plans_cost_calculation

        out["cost_calculation"] = (
            capo_cost_optimization_hub.types.savings_plans_cost_calculation._deserialize_aws_json_1_0(
                data["costCalculation"]
            )
        )
    return out
