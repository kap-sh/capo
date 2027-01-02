"""Generated from Smithy shape ``com.amazonaws.efs#ModifyMountTargetSecurityGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.mount_target_id
    import capo_efs.types.security_groups


class ModifyMountTargetSecurityGroupsRequest(TypedDict, closed=True):
    mount_target_id: "capo_efs.types.mount_target_id.MountTargetId"
    """<p>The ID of the mount target whose security groups you want to modify.</p>"""
    security_groups: NotRequired["capo_efs.types.security_groups.SecurityGroups"]
    """<p>An array of VPC security group IDs. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ModifyMountTargetSecurityGroupsRequest) -> dict:
    out: dict = {}
    if "security_groups" in value:
        import capo_efs.types.security_groups

        out["SecurityGroups"] = capo_efs.types.security_groups._serialize_json(
            value["security_groups"]
        )
    return out
