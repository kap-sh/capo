"""Generated from Smithy shape ``com.amazonaws.swf#CountPendingActivityTasksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_swf.types.domain_name
    import capo_swf.types.task_list


class CountPendingActivityTasksInput(TypedDict, closed=True):
    domain: "capo_swf.types.domain_name.DomainName"
    """<p>The name of the domain that contains the task list.</p>"""
    task_list: "capo_swf.types.task_list.TaskList"
    """<p>The name of the task list.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CountPendingActivityTasksInput) -> dict:
    out: dict = {}
    out["domain"] = value["domain"]
    import capo_swf.types.task_list

    out["taskList"] = capo_swf.types.task_list._serialize_aws_json_1_0(
        value["task_list"]
    )
    return out
