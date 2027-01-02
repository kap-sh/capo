"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UpdateGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.criticality
    import capo_resource_groups.types.description
    import capo_resource_groups.types.display_name
    import capo_resource_groups.types.group_name
    import capo_resource_groups.types.group_string_v2
    import capo_resource_groups.types.owner


class UpdateGroupInput(TypedDict, closed=True):
    group_name: NotRequired["capo_resource_groups.types.group_name.GroupName"]
    """<p>Don't use this parameter. Use <code>Group</code> instead.</p>"""
    group: NotRequired["capo_resource_groups.types.group_string_v2.GroupStringV2"]
    """<p>The name or the ARN of the resource group to update.</p>"""
    description: NotRequired["capo_resource_groups.types.description.Description"]
    """<p>The new description that you want to update the resource group with. Descriptions can contain letters, numbers, hyphens, underscores, periods, and spaces.</p>"""
    criticality: NotRequired["capo_resource_groups.types.criticality.Criticality"]
    """<p>The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical.</p>"""
    owner: NotRequired["capo_resource_groups.types.owner.Owner"]
    """<p>A name, email address or other identifier for the person or group who is considered as the owner of this application group within your organization. </p>"""
    display_name: NotRequired["capo_resource_groups.types.display_name.DisplayName"]
    """<p>The name of the application group, which you can change at any time. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGroupInput) -> dict:
    out: dict = {}
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    if "group" in value:
        out["Group"] = value["group"]
    if "description" in value:
        out["Description"] = value["description"]
    if "criticality" in value:
        out["Criticality"] = value["criticality"]
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    return out
