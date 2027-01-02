"""Generated from Smithy shape ``com.amazonaws.glue#ListColumnStatisticsTaskRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.column_statistics_task_run_id_list
    import capo_glue.types.token


class ListColumnStatisticsTaskRunsResponse(TypedDict, closed=True):
    column_statistics_task_run_ids: NotRequired[
        "capo_glue.types.column_statistics_task_run_id_list.ColumnStatisticsTaskRunIdList"
    ]
    """<p>A list of column statistics task run IDs.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if not all task run IDs have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListColumnStatisticsTaskRunsResponse:
    out: ListColumnStatisticsTaskRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ColumnStatisticsTaskRunIds") is not None:
        import capo_glue.types.column_statistics_task_run_id_list

        out["column_statistics_task_run_ids"] = (
            capo_glue.types.column_statistics_task_run_id_list._deserialize_aws_json_1_1(
                data["ColumnStatisticsTaskRunIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
