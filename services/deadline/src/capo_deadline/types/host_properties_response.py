"""Generated from Smithy shape ``com.amazonaws.deadline#HostPropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.aws_region
    import capo_deadline.types.host_name
    import capo_deadline.types.instance_type
    import capo_deadline.types.ip_addresses
    import capo_deadline.types.string


class HostPropertiesResponse(TypedDict, closed=True):
    ip_addresses: NotRequired["capo_deadline.types.ip_addresses.IpAddresses"]
    """The IP address of the host."""
    host_name: NotRequired["capo_deadline.types.host_name.HostName"]
    """The host name."""
    ec2_instance_arn: NotRequired["capo_deadline.types.string.String"]
    """The ARN of the host EC2 instance."""
    ec2_instance_type: NotRequired["capo_deadline.types.instance_type.InstanceType"]
    """The instance type of the host EC2 instance."""
    region: NotRequired["capo_deadline.types.aws_region.AwsRegion"]
    """The Amazon Web Services Region (for example, <code>us-west-2</code>) in which the host is running. For a worker in a multi-Region fleet, this can differ from the Region of the fleet's farm."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HostPropertiesResponse:
    out: HostPropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ipAddresses") is not None:
        import capo_deadline.types.ip_addresses

        out["ip_addresses"] = capo_deadline.types.ip_addresses._deserialize_json(
            data["ipAddresses"]
        )
    if data.get("hostName") is not None:
        out["host_name"] = data["hostName"]
    if data.get("ec2InstanceArn") is not None:
        out["ec2_instance_arn"] = data["ec2InstanceArn"]
    if data.get("ec2InstanceType") is not None:
        out["ec2_instance_type"] = data["ec2InstanceType"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    return out
