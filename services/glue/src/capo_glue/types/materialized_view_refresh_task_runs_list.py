"""Generated from Smithy shape ``com.amazonaws.glue#MaterializedViewRefreshTaskRunsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.materialized_view_refresh_task_run

MaterializedViewRefreshTaskRunsList: TypeAlias = list[
    "capo_glue.types.materialized_view_refresh_task_run.MaterializedViewRefreshTaskRun"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MaterializedViewRefreshTaskRunsList:
    import capo_glue.types.materialized_view_refresh_task_run

    out: MaterializedViewRefreshTaskRunsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.materialized_view_refresh_task_run._deserialize_aws_json_1_1(
                item
            )
        )
    return out
