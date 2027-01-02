"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeReplaceRootVolumeTasksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.replace_root_volume_tasks
    import capo_ec2.types.string


class DescribeReplaceRootVolumeTasksResult(TypedDict, closed=True):
    replace_root_volume_tasks: NotRequired[
        "capo_ec2.types.replace_root_volume_tasks.ReplaceRootVolumeTasks"
    ]
    """<p>Information about the root volume replacement task.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeReplaceRootVolumeTasksResult:
    out: DescribeReplaceRootVolumeTasksResult = {}  # type: ignore[typeddict-item]
    child_replace_root_volume_tasks = el.find("replaceRootVolumeTaskSet")
    if child_replace_root_volume_tasks is not None:
        import capo_ec2.types.replace_root_volume_tasks

        out["replace_root_volume_tasks"] = (
            capo_ec2.types.replace_root_volume_tasks._deserialize_ec2_query(
                child_replace_root_volume_tasks
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
