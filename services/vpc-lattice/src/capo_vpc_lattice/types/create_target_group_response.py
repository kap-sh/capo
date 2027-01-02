"""Generated from Smithy shape ``com.amazonaws.vpclattice#CreateTargetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.target_group_arn
    import capo_vpc_lattice.types.target_group_config
    import capo_vpc_lattice.types.target_group_id
    import capo_vpc_lattice.types.target_group_name
    import capo_vpc_lattice.types.target_group_status
    import capo_vpc_lattice.types.target_group_type


class CreateTargetGroupResponse(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.target_group_id.TargetGroupId"]
    """<p>The ID of the target group.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.target_group_arn.TargetGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the target group.</p>"""
    name: NotRequired["capo_vpc_lattice.types.target_group_name.TargetGroupName"]
    """<p>The name of the target group.</p>"""
    type: NotRequired["capo_vpc_lattice.types.target_group_type.TargetGroupType"]
    """<p>The type of target group.</p>"""
    config: NotRequired["capo_vpc_lattice.types.target_group_config.TargetGroupConfig"]
    """<p>The target group configuration.</p>"""
    status: NotRequired["capo_vpc_lattice.types.target_group_status.TargetGroupStatus"]
    """<p>The status. You can retry the operation if the status is <code>CREATE_FAILED</code>. However, if you retry it while the status is <code>CREATE_IN_PROGRESS</code>, there is no change in the status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTargetGroupResponse:
    out: CreateTargetGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("config") is not None:
        import capo_vpc_lattice.types.target_group_config

        out["config"] = capo_vpc_lattice.types.target_group_config._deserialize_json(
            data["config"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
