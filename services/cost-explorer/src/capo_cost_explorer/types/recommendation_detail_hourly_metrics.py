"""Generated from Smithy shape ``com.amazonaws.costexplorer#RecommendationDetailHourlyMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.zoned_date_time


class RecommendationDetailHourlyMetrics(TypedDict, closed=True):
    start_time: NotRequired["capo_cost_explorer.types.zoned_date_time.ZonedDateTime"]
    estimated_on_demand_cost: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the lookback period.</p>"""
    current_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The current amount of Savings Plans eligible usage that the Savings Plan covered.</p>"""
    estimated_coverage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated coverage amount based on the recommended Savings Plan.</p>"""
    estimated_new_commitment_utilization: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The estimated utilization for the recommended Savings Plan.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecommendationDetailHourlyMetrics:
    out: RecommendationDetailHourlyMetrics = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    if data.get("EstimatedOnDemandCost") is not None:
        out["estimated_on_demand_cost"] = data["EstimatedOnDemandCost"]
    if data.get("CurrentCoverage") is not None:
        out["current_coverage"] = data["CurrentCoverage"]
    if data.get("EstimatedCoverage") is not None:
        out["estimated_coverage"] = data["EstimatedCoverage"]
    if data.get("EstimatedNewCommitmentUtilization") is not None:
        out["estimated_new_commitment_utilization"] = data[
            "EstimatedNewCommitmentUtilization"
        ]
    return out
