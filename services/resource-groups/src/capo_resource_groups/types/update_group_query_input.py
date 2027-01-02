"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UpdateGroupQueryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_name
    import capo_resource_groups.types.group_string
    import capo_resource_groups.types.resource_query


class UpdateGroupQueryInput(TypedDict, closed=True):
    group_name: NotRequired["capo_resource_groups.types.group_name.GroupName"]
    """<p>Don't use this parameter. Use <code>Group</code> instead.</p>"""
    group: NotRequired["capo_resource_groups.types.group_string.GroupString"]
    """<p>The name or the Amazon resource name (ARN) of the resource group to query.</p>"""
    resource_query: "capo_resource_groups.types.resource_query.ResourceQuery"
    """<p>The resource query to determine which Amazon Web Services resources are members of this resource group.</p> <note> <p>A resource group can contain either a <code>Configuration</code> or a <code>ResourceQuery</code>, but not both.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGroupQueryInput) -> dict:
    out: dict = {}
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    if "group" in value:
        out["Group"] = value["group"]
    import capo_resource_groups.types.resource_query

    out["ResourceQuery"] = capo_resource_groups.types.resource_query._serialize_json(
        value["resource_query"]
    )
    return out
