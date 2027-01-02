"""Generated from Smithy shape ``com.amazonaws.resourcegroups#CancelTagSyncTaskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.tag_sync_task_arn


class CancelTagSyncTaskInput(TypedDict, closed=True):
    task_arn: "capo_resource_groups.types.tag_sync_task_arn.TagSyncTaskArn"
    """<p>The Amazon resource name (ARN) of the tag-sync task. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelTagSyncTaskInput) -> dict:
    out: dict = {}
    out["TaskArn"] = value["task_arn"]
    return out
