"""Generated from Smithy shape ``com.amazonaws.quicksight#VPCConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.network_interface_list
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.security_group_id_list
    import capo_quicksight.types.string
    import capo_quicksight.types.string_list
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.vpc_connection_availability_status
    import capo_quicksight.types.vpc_connection_resource_id_unrestricted
    import capo_quicksight.types.vpc_connection_resource_status


class VPCConnectionSummary(TypedDict, closed=True):
    vpc_connection_id: NotRequired[
        "capo_quicksight.types.vpc_connection_resource_id_unrestricted.VPCConnectionResourceIdUnrestricted"
    ]
    """<p>The ID of the VPC connection that you're creating. This ID is a unique identifier for each Amazon Web Services Region in an Amazon Web Services account.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the VPC connection.</p>"""
    name: NotRequired["capo_quicksight.types.resource_name.ResourceName"]
    """<p>The display name for the VPC connection.</p>"""
    vpc_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon EC2 VPC ID associated with the VPC connection.</p>"""
    security_group_ids: NotRequired[
        "capo_quicksight.types.security_group_id_list.SecurityGroupIdList"
    ]
    """<p>The Amazon EC2 security group IDs associated with the VPC connection.</p>"""
    dns_resolvers: NotRequired["capo_quicksight.types.string_list.StringList"]
    """<p>A list of IP addresses of DNS resolver endpoints for the VPC connection.</p>"""
    status: NotRequired[
        "capo_quicksight.types.vpc_connection_resource_status.VPCConnectionResourceStatus"
    ]
    """<p>The status of the VPC connection.</p>"""
    availability_status: NotRequired[
        "capo_quicksight.types.vpc_connection_availability_status.VPCConnectionAvailabilityStatus"
    ]
    """<p>The availability status of the VPC connection.</p>"""
    network_interfaces: NotRequired[
        "capo_quicksight.types.network_interface_list.NetworkInterfaceList"
    ]
    """<p>A list of network interfaces.</p>"""
    role_arn: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ARN of the IAM role associated with the VPC connection.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the VPC connection was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the VPC connection was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VPCConnectionSummary:
    out: VPCConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("VPCConnectionId") is not None:
        out["vpc_connection_id"] = data["VPCConnectionId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("VPCId") is not None:
        out["vpc_id"] = data["VPCId"]
    if data.get("SecurityGroupIds") is not None:
        import capo_quicksight.types.security_group_id_list

        out["security_group_ids"] = (
            capo_quicksight.types.security_group_id_list._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    if data.get("DnsResolvers") is not None:
        import capo_quicksight.types.string_list

        out["dns_resolvers"] = capo_quicksight.types.string_list._deserialize_json(
            data["DnsResolvers"]
        )
    if data.get("Status") is not None:
        import capo_quicksight.types.vpc_connection_resource_status

        out["status"] = (
            capo_quicksight.types.vpc_connection_resource_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("AvailabilityStatus") is not None:
        import capo_quicksight.types.vpc_connection_availability_status

        out["availability_status"] = (
            capo_quicksight.types.vpc_connection_availability_status._deserialize_json(
                data["AvailabilityStatus"]
            )
        )
    if data.get("NetworkInterfaces") is not None:
        import capo_quicksight.types.network_interface_list

        out["network_interfaces"] = (
            capo_quicksight.types.network_interface_list._deserialize_json(
                data["NetworkInterfaces"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    return out
