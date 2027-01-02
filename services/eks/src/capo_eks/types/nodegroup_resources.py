"""Generated from Smithy shape ``com.amazonaws.eks#NodegroupResources``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.auto_scaling_group_list
    import capo_eks.types.string


class NodegroupResources(TypedDict, closed=True):
    auto_scaling_groups: NotRequired[
        "capo_eks.types.auto_scaling_group_list.AutoScalingGroupList"
    ]
    """<p>The Auto Scaling groups associated with the node group.</p>"""
    remote_access_security_group: NotRequired["capo_eks.types.string.String"]
    """<p>The remote access security group associated with the node group. This security group controls SSH access to the nodes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodegroupResources:
    out: NodegroupResources = {}  # type: ignore[typeddict-item]
    if data.get("autoScalingGroups") is not None:
        import capo_eks.types.auto_scaling_group_list

        out["auto_scaling_groups"] = (
            capo_eks.types.auto_scaling_group_list._deserialize_json(
                data["autoScalingGroups"]
            )
        )
    if data.get("remoteAccessSecurityGroup") is not None:
        out["remote_access_security_group"] = data["remoteAccessSecurityGroup"]
    return out
