"""Generated from Smithy shape ``com.amazonaws.resourcegroups#ListTagSyncTasksFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_arn_v2
    import capo_resource_groups.types.group_name


class ListTagSyncTasksFilter(TypedDict, closed=True):
    group_arn: NotRequired["capo_resource_groups.types.group_arn_v2.GroupArnV2"]
    """<p>The Amazon resource name (ARN) of the application group. </p>"""
    group_name: NotRequired["capo_resource_groups.types.group_name.GroupName"]
    """<p>The name of the application group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagSyncTasksFilter) -> dict:
    out: dict = {}
    if "group_arn" in value:
        out["GroupArn"] = value["group_arn"]
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    return out
