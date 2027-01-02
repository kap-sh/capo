"""Generated from Smithy shape ``com.amazonaws.glue#GetColumnStatisticsTaskRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_statistics_task_runs_list
    import capo_glue.types.token


class GetColumnStatisticsTaskRunsResponse(TypedDict, closed=True):
    column_statistics_task_runs: NotRequired[
        "capo_glue.types.column_statistics_task_runs_list.ColumnStatisticsTaskRunsList"
    ]
    """<p>A list of column statistics task runs.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if not all task runs have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetColumnStatisticsTaskRunsResponse:
    out: GetColumnStatisticsTaskRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ColumnStatisticsTaskRuns") is not None:
        import capo_glue.types.column_statistics_task_runs_list

        out["column_statistics_task_runs"] = (
            capo_glue.types.column_statistics_task_runs_list._deserialize_aws_json_1_1(
                data["ColumnStatisticsTaskRuns"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
