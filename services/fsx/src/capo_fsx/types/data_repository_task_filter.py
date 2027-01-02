"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTaskFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_task_filter_name
    import capo_fsx.types.data_repository_task_filter_values


class DataRepositoryTaskFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.data_repository_task_filter_name.DataRepositoryTaskFilterName"
    ]
    """<p>Name of the task property to use in filtering the tasks returned in the response.</p> <ul> <li> <p>Use <code>file-system-id</code> to retrieve data repository tasks for specific file systems.</p> </li> <li> <p>Use <code>task-lifecycle</code> to retrieve data repository tasks with one or more specific lifecycle states, as follows: CANCELED, EXECUTING, FAILED, PENDING, and SUCCEEDED.</p> </li> </ul>"""
    values: NotRequired[
        "capo_fsx.types.data_repository_task_filter_values.DataRepositoryTaskFilterValues"
    ]
    """<p>Use Values to include the specific file system IDs and task lifecycle states for the filters you are using.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataRepositoryTaskFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_fsx.types.data_repository_task_filter_name

        out["Name"] = (
            capo_fsx.types.data_repository_task_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_fsx.types.data_repository_task_filter_values

        out["Values"] = (
            capo_fsx.types.data_repository_task_filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
