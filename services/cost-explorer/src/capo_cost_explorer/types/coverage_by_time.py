"""Generated from Smithy shape ``com.amazonaws.costexplorer#CoverageByTime``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.coverage
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.reservation_coverage_groups


class CoverageByTime(TypedDict, closed=True):
    time_period: NotRequired["capo_cost_explorer.types.date_interval.DateInterval"]
    """<p>The period that this coverage was used over.</p>"""
    groups: NotRequired[
        "capo_cost_explorer.types.reservation_coverage_groups.ReservationCoverageGroups"
    ]
    """<p>The groups of instances that the reservation covered.</p>"""
    total: NotRequired["capo_cost_explorer.types.coverage.Coverage"]
    """<p>The total reservation coverage, in hours.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CoverageByTime:
    out: CoverageByTime = {}  # type: ignore[typeddict-item]
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval._deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    if data.get("Groups") is not None:
        import capo_cost_explorer.types.reservation_coverage_groups

        out["groups"] = (
            capo_cost_explorer.types.reservation_coverage_groups._deserialize_aws_json_1_1(
                data["Groups"]
            )
        )
    if data.get("Total") is not None:
        import capo_cost_explorer.types.coverage

        out["total"] = capo_cost_explorer.types.coverage._deserialize_aws_json_1_1(
            data["Total"]
        )
    return out
