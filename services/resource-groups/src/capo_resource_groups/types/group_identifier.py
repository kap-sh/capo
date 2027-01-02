"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.criticality
    import capo_resource_groups.types.description
    import capo_resource_groups.types.display_name
    import capo_resource_groups.types.group_arn
    import capo_resource_groups.types.group_name
    import capo_resource_groups.types.owner


class GroupIdentifier(TypedDict, closed=True):
    group_name: NotRequired["capo_resource_groups.types.group_name.GroupName"]
    """<p>The name of the resource group.</p>"""
    group_arn: NotRequired["capo_resource_groups.types.group_arn.GroupArn"]
    """<p>The Amazon resource name (ARN) of the resource group.</p>"""
    description: NotRequired["capo_resource_groups.types.description.Description"]
    """<p>The description of the application group. </p>"""
    criticality: NotRequired["capo_resource_groups.types.criticality.Criticality"]
    """<p>The critical rank of the application group on a scale of 1 to 10, with a rank of 1 being the most critical, and a rank of 10 being least critical.</p>"""
    owner: NotRequired["capo_resource_groups.types.owner.Owner"]
    """<p>A name, email address or other identifier for the person or group who is considered as the owner of this group within your organization. </p>"""
    display_name: NotRequired["capo_resource_groups.types.display_name.DisplayName"]
    """<p>The name of the application group, which you can change at any time. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupIdentifier:
    out: GroupIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("GroupArn") is not None:
        out["group_arn"] = data["GroupArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Criticality") is not None:
        out["criticality"] = data["Criticality"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out
