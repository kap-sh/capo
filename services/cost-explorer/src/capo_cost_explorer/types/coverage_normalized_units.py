"""Generated from Smithy shape ``com.amazonaws.costexplorer#CoverageNormalizedUnits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.coverage_normalized_units_percentage
    import capo_cost_explorer.types.on_demand_normalized_units
    import capo_cost_explorer.types.reserved_normalized_units
    import capo_cost_explorer.types.total_running_normalized_units


class CoverageNormalizedUnits(TypedDict, closed=True):
    on_demand_normalized_units: NotRequired[
        "capo_cost_explorer.types.on_demand_normalized_units.OnDemandNormalizedUnits"
    ]
    """<p>The number of normalized units that are covered by On-Demand Instances instead of a reservation.</p>"""
    reserved_normalized_units: NotRequired[
        "capo_cost_explorer.types.reserved_normalized_units.ReservedNormalizedUnits"
    ]
    """<p>The number of normalized units that a reservation covers.</p>"""
    total_running_normalized_units: NotRequired[
        "capo_cost_explorer.types.total_running_normalized_units.TotalRunningNormalizedUnits"
    ]
    """<p>The total number of normalized units that you used.</p>"""
    coverage_normalized_units_percentage: NotRequired[
        "capo_cost_explorer.types.coverage_normalized_units_percentage.CoverageNormalizedUnitsPercentage"
    ]
    """<p>The percentage of your used instance normalized units that a reservation covers.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CoverageNormalizedUnits:
    out: CoverageNormalizedUnits = {}  # type: ignore[typeddict-item]
    if data.get("OnDemandNormalizedUnits") is not None:
        out["on_demand_normalized_units"] = data["OnDemandNormalizedUnits"]
    if data.get("ReservedNormalizedUnits") is not None:
        out["reserved_normalized_units"] = data["ReservedNormalizedUnits"]
    if data.get("TotalRunningNormalizedUnits") is not None:
        out["total_running_normalized_units"] = data["TotalRunningNormalizedUnits"]
    if data.get("CoverageNormalizedUnitsPercentage") is not None:
        out["coverage_normalized_units_percentage"] = data[
            "CoverageNormalizedUnitsPercentage"
        ]
    return out
