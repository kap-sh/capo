"""Generated from Smithy shape ``com.amazonaws.vpclattice#TargetGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.ip_address_type
    import capo_vpc_lattice.types.lambda_event_structure_version
    import capo_vpc_lattice.types.port
    import capo_vpc_lattice.types.service_arn_list
    import capo_vpc_lattice.types.target_group_arn
    import capo_vpc_lattice.types.target_group_id
    import capo_vpc_lattice.types.target_group_name
    import capo_vpc_lattice.types.target_group_protocol
    import capo_vpc_lattice.types.target_group_status
    import capo_vpc_lattice.types.target_group_type
    import capo_vpc_lattice.types.timestamp
    import capo_vpc_lattice.types.vpc_id


class TargetGroupSummary(TypedDict, closed=True):
    id: NotRequired["capo_vpc_lattice.types.target_group_id.TargetGroupId"]
    """<p>The ID of the target group.</p>"""
    arn: NotRequired["capo_vpc_lattice.types.target_group_arn.TargetGroupArn"]
    """<p>The ARN (Amazon Resource Name) of the target group.</p>"""
    name: NotRequired["capo_vpc_lattice.types.target_group_name.TargetGroupName"]
    """<p>The name of the target group.</p>"""
    type: NotRequired["capo_vpc_lattice.types.target_group_type.TargetGroupType"]
    """<p>The target group type.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the target group was created, in ISO-8601 format.</p>"""
    port: NotRequired["capo_vpc_lattice.types.port.Port"]
    """<p>The port of the target group.</p>"""
    protocol: NotRequired[
        "capo_vpc_lattice.types.target_group_protocol.TargetGroupProtocol"
    ]
    """<p>The protocol of the target group.</p>"""
    ip_address_type: NotRequired["capo_vpc_lattice.types.ip_address_type.IpAddressType"]
    """<p>The type of IP address used for the target group. The possible values are <code>IPV4</code> and <code>IPV6</code>. This is an optional parameter. If not specified, the default is <code>IPV4</code>.</p>"""
    vpc_identifier: NotRequired["capo_vpc_lattice.types.vpc_id.VpcId"]
    """<p>The ID of the VPC of the target group.</p>"""
    last_updated_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the target group was last updated, in ISO-8601 format.</p>"""
    status: NotRequired["capo_vpc_lattice.types.target_group_status.TargetGroupStatus"]
    """<p>The status.</p>"""
    service_arns: NotRequired["capo_vpc_lattice.types.service_arn_list.ServiceArnList"]
    """<p>The Amazon Resource Names (ARNs) of the service.</p>"""
    lambda_event_structure_version: NotRequired[
        "capo_vpc_lattice.types.lambda_event_structure_version.LambdaEventStructureVersion"
    ]
    """<p>The version of the event structure that your Lambda function receives. Supported only if the target group type is <code>LAMBDA</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetGroupSummary:
    out: TargetGroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("protocol") is not None:
        out["protocol"] = data["protocol"]
    if data.get("ipAddressType") is not None:
        out["ip_address_type"] = data["ipAddressType"]
    if data.get("vpcIdentifier") is not None:
        out["vpc_identifier"] = data["vpcIdentifier"]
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
    if data.get("lambdaEventStructureVersion") is not None:
        out["lambda_event_structure_version"] = data["lambdaEventStructureVersion"]
    return out
