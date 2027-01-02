"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetQueryStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.date_time
    import capo_lakeformation.types.execution_statistics
    import capo_lakeformation.types.planning_statistics


class GetQueryStatisticsResponse(TypedDict, closed=True):
    execution_statistics: NotRequired[
        "capo_lakeformation.types.execution_statistics.ExecutionStatistics"
    ]
    """<p>An <code>ExecutionStatistics</code> structure containing execution statistics.</p>"""
    planning_statistics: NotRequired[
        "capo_lakeformation.types.planning_statistics.PlanningStatistics"
    ]
    """<p>A <code>PlanningStatistics</code> structure containing query planning statistics.</p>"""
    query_submission_time: NotRequired["capo_lakeformation.types.date_time.DateTime"]
    """<p>The time that the query was submitted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetQueryStatisticsResponse:
    out: GetQueryStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionStatistics") is not None:
        import capo_lakeformation.types.execution_statistics

        out["execution_statistics"] = (
            capo_lakeformation.types.execution_statistics._deserialize_json(
                data["ExecutionStatistics"]
            )
        )
    if data.get("PlanningStatistics") is not None:
        import capo_lakeformation.types.planning_statistics

        out["planning_statistics"] = (
            capo_lakeformation.types.planning_statistics._deserialize_json(
                data["PlanningStatistics"]
            )
        )
    if data.get("QuerySubmissionTime") is not None:
        import capo_lakeformation.types.date_time

        out["query_submission_time"] = (
            capo_lakeformation.types.date_time._deserialize_json(
                data["QuerySubmissionTime"]
            )
        )
    return out
