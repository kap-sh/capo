"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeMacModificationTasksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.mac_modification_task_list
    import capo_ec2.types.string


class DescribeMacModificationTasksResult(TypedDict, closed=True):
    mac_modification_tasks: NotRequired[
        "capo_ec2.types.mac_modification_task_list.MacModificationTaskList"
    ]
    """<p>Information about the tasks.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeMacModificationTasksResult:
    out: DescribeMacModificationTasksResult = {}  # type: ignore[typeddict-item]
    child_mac_modification_tasks = el.find("macModificationTaskSet")
    if child_mac_modification_tasks is not None:
        import capo_ec2.types.mac_modification_task_list

        out["mac_modification_tasks"] = (
            capo_ec2.types.mac_modification_task_list._deserialize_ec2_query(
                child_mac_modification_tasks
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
