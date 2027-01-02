"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UngroupResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_string_v2
    import capo_resource_groups.types.resource_arn_list


class UngroupResourcesInput(TypedDict, closed=True):
    group: "capo_resource_groups.types.group_string_v2.GroupStringV2"
    """<p>The name or the Amazon resource name (ARN) of the resource group from which to remove the resources.</p>"""
    resource_arns: "capo_resource_groups.types.resource_arn_list.ResourceArnList"
    """<p>The Amazon resource names (ARNs) of the resources to be removed from the group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UngroupResourcesInput) -> dict:
    out: dict = {}
    out["Group"] = value["group"]
    import capo_resource_groups.types.resource_arn_list

    out["ResourceArns"] = capo_resource_groups.types.resource_arn_list._serialize_json(
        value["resource_arns"]
    )
    return out
