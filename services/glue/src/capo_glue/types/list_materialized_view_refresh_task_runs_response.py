"""Generated from Smithy shape ``com.amazonaws.glue#ListMaterializedViewRefreshTaskRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.materialized_view_refresh_task_runs_list
    import capo_glue.types.token


class ListMaterializedViewRefreshTaskRunsResponse(TypedDict, closed=True):
    materialized_view_refresh_task_runs: NotRequired[
        "capo_glue.types.materialized_view_refresh_task_runs_list.MaterializedViewRefreshTaskRunsList"
    ]
    """<p>The results of the ListMaterializedViewRefreshTaskRuns action. </p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if not all task run IDs have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListMaterializedViewRefreshTaskRunsResponse:
    out: ListMaterializedViewRefreshTaskRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MaterializedViewRefreshTaskRuns") is not None:
        import capo_glue.types.materialized_view_refresh_task_runs_list

        out["materialized_view_refresh_task_runs"] = (
            capo_glue.types.materialized_view_refresh_task_runs_list._deserialize_aws_json_1_1(
                data["MaterializedViewRefreshTaskRuns"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
