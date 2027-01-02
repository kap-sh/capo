"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansCoverageData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class SavingsPlansCoverageData(TypedDict, closed=True):
    spend_covered_by_savings_plans: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The amount of your Amazon Web Services usage that's covered by a Savings Plans.</p>"""
    on_demand_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The cost of your Amazon Web Services usage at the public On-Demand rate.</p>"""
    total_cost: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The total cost of your Amazon Web Services usage, regardless of your purchase option.</p>"""
    coverage_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The percentage of your existing Savings Plans covered usage, divided by all of your eligible Savings Plans usage in an account (or set of accounts).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansCoverageData:
    out: SavingsPlansCoverageData = {}  # type: ignore[typeddict-item]
    if data.get("SpendCoveredBySavingsPlans") is not None:
        out["spend_covered_by_savings_plans"] = data["SpendCoveredBySavingsPlans"]
    if data.get("OnDemandCost") is not None:
        out["on_demand_cost"] = data["OnDemandCost"]
    if data.get("TotalCost") is not None:
        out["total_cost"] = data["TotalCost"]
    if data.get("CoveragePercentage") is not None:
        out["coverage_percentage"] = data["CoveragePercentage"]
    return out
