"""Generated from Smithy shape ``com.amazonaws.costexplorer#CoverageHours``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.coverage_hours_percentage
    import capo_cost_explorer.types.on_demand_hours
    import capo_cost_explorer.types.reserved_hours
    import capo_cost_explorer.types.total_running_hours


class CoverageHours(TypedDict, closed=True):
    on_demand_hours: NotRequired[
        "capo_cost_explorer.types.on_demand_hours.OnDemandHours"
    ]
    """<p>The number of instance running hours that On-Demand Instances covered.</p>"""
    reserved_hours: NotRequired["capo_cost_explorer.types.reserved_hours.ReservedHours"]
    """<p>The number of instance running hours that reservations covered.</p>"""
    total_running_hours: NotRequired[
        "capo_cost_explorer.types.total_running_hours.TotalRunningHours"
    ]
    """<p>The total instance usage, in hours.</p>"""
    coverage_hours_percentage: NotRequired[
        "capo_cost_explorer.types.coverage_hours_percentage.CoverageHoursPercentage"
    ]
    """<p>The percentage of instance hours that a reservation covered.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CoverageHours:
    out: CoverageHours = {}  # type: ignore[typeddict-item]
    if data.get("OnDemandHours") is not None:
        out["on_demand_hours"] = data["OnDemandHours"]
    if data.get("ReservedHours") is not None:
        out["reserved_hours"] = data["ReservedHours"]
    if data.get("TotalRunningHours") is not None:
        out["total_running_hours"] = data["TotalRunningHours"]
    if data.get("CoverageHoursPercentage") is not None:
        out["coverage_hours_percentage"] = data["CoverageHoursPercentage"]
    return out
