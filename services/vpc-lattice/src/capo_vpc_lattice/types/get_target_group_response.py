"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetTargetGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.service_arn_list
    import capo_vpc_lattice.types.target_group_arn
    import capo_vpc_lattice.types.target_group_config
    import capo_vpc_lattice.types.target_group_id
    import capo_vpc_lattice.types.target_group_name
    import capo_vpc_lattice.types.target_group_status
    import capo_vpc_lattice.types.target_group_type
    import capo_vpc_lattice.types.timestamp


class GetTargetGroupResponse(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.target_group_id.TargetGroupId"]
    """<p>The ID of the target group.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.target_group_arn.TargetGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the target group.</p>"""
    name: NotRequired["capo_vpc_lattice.types.target_group_name.TargetGroupName"]
    """<p>The name of the target group.</p>"""
    type: NotRequired["capo_vpc_lattice.types.target_group_type.TargetGroupType"]
    """<p>The target group type.</p>"""
    config: NotRequired["capo_vpc_lattice.types.target_group_config.TargetGroupConfig"]
    """<p>The target group configuration.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the target group was created, in ISO-8601 format.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the target group was last updated, in ISO-8601 format.</p>"""
    status: NotRequired["capo_vpc_lattice.types.target_group_status.TargetGroupStatus"]
    """<p>The status.</p>"""
    service_arns: NotRequired["capo_vpc_lattice.types.service_arn_list.ServiceArnList"]
    """<p>The Amazon Resource Names (ARNs) of the service.</p>"""
    failure_message: NotRequired["str"]
    """<p>The failure message.</p>"""
    failure_code: NotRequired["str"]
    """<p>The failure code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTargetGroupResponse:
    out: GetTargetGroupResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["last_updated_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("serviceArns") is not None:
        import capo_vpc_lattice.types.service_arn_list

        out["service_arns"] = capo_vpc_lattice.types.service_arn_list._deserialize_json(
            data["serviceArns"]
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    return out
