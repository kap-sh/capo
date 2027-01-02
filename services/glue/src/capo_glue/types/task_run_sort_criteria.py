"""Generated from Smithy shape ``com.amazonaws.glue#TaskRunSortCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.sort_direction_type
    import capo_glue.types.task_run_sort_column_type


class TaskRunSortCriteria(TypedDict, closed=True):
    column: "capo_glue.types.task_run_sort_column_type.TaskRunSortColumnType"
    """<p>The column to be used to sort the list of task runs for the machine learning transform.</p>"""
    sort_direction: "capo_glue.types.sort_direction_type.SortDirectionType"
    """<p>The sort direction to be used to sort the list of task runs for the machine learning transform.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TaskRunSortCriteria) -> dict:
    out: dict = {}
    import capo_glue.types.task_run_sort_column_type

    out["Column"] = capo_glue.types.task_run_sort_column_type._serialize_aws_json_1_1(
        value["column"]
    )
    import capo_glue.types.sort_direction_type

    out["SortDirection"] = capo_glue.types.sort_direction_type._serialize_aws_json_1_1(
        value["sort_direction"]
    )
    return out
