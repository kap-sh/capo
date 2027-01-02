"""Generated from Smithy shape ``com.amazonaws.costexplorer#Coverage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.coverage_cost
    import capo_cost_explorer.types.coverage_hours
    import capo_cost_explorer.types.coverage_normalized_units


class Coverage(TypedDict, closed=True):
    coverage_hours: NotRequired["capo_cost_explorer.types.coverage_hours.CoverageHours"]
    """<p>The amount of instance usage that the reservation covered, in hours.</p>"""
    coverage_normalized_units: NotRequired[
        "capo_cost_explorer.types.coverage_normalized_units.CoverageNormalizedUnits"
    ]
    """<p>The amount of instance usage that the reservation covered, in normalized units.</p>"""
    coverage_cost: NotRequired["capo_cost_explorer.types.coverage_cost.CoverageCost"]
    """<p>The cost of the On-Demand Instance usage that reservations didn't cover, at public On-Demand rates.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Coverage:
    out: Coverage = {}  # type: ignore[typeddict-item]
    if data.get("CoverageHours") is not None:
        import capo_cost_explorer.types.coverage_hours

        out["coverage_hours"] = (
            capo_cost_explorer.types.coverage_hours._deserialize_aws_json_1_1(
                data["CoverageHours"]
            )
        )
    if data.get("CoverageNormalizedUnits") is not None:
        import capo_cost_explorer.types.coverage_normalized_units

        out["coverage_normalized_units"] = (
            capo_cost_explorer.types.coverage_normalized_units._deserialize_aws_json_1_1(
                data["CoverageNormalizedUnits"]
            )
        )
    if data.get("CoverageCost") is not None:
        import capo_cost_explorer.types.coverage_cost

        out["coverage_cost"] = (
            capo_cost_explorer.types.coverage_cost._deserialize_aws_json_1_1(
                data["CoverageCost"]
            )
        )
    return out
