"""Generated from Smithy shape ``com.amazonaws.glue#GetMaterializedViewRefreshTaskRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.materialized_view_refresh_task_run


class GetMaterializedViewRefreshTaskRunResponse(TypedDict, closed=True):
    materialized_view_refresh_task_run: NotRequired[
        "capo_glue.types.materialized_view_refresh_task_run.MaterializedViewRefreshTaskRun"
    ]
    """<p>A MaterializedViewRefreshTaskRun object representing the details of the task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMaterializedViewRefreshTaskRunResponse:
    out: GetMaterializedViewRefreshTaskRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("MaterializedViewRefreshTaskRun") is not None:
        import capo_glue.types.materialized_view_refresh_task_run

        out["materialized_view_refresh_task_run"] = (
            capo_glue.types.materialized_view_refresh_task_run._deserialize_aws_json_1_1(
                data["MaterializedViewRefreshTaskRun"]
            )
        )
    return out
