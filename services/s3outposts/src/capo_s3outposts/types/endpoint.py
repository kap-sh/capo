"""Generated from Smithy shape ``com.amazonaws.s3outposts#Endpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3outposts.types.cidr_block
    import capo_s3outposts.types.creation_time
    import capo_s3outposts.types.customer_owned_ipv4_pool
    import capo_s3outposts.types.endpoint_access_type
    import capo_s3outposts.types.endpoint_arn
    import capo_s3outposts.types.endpoint_status
    import capo_s3outposts.types.failed_reason
    import capo_s3outposts.types.network_interfaces
    import capo_s3outposts.types.outpost_id
    import capo_s3outposts.types.security_group_id
    import capo_s3outposts.types.subnet_id
    import capo_s3outposts.types.vpc_id


class Endpoint(TypedDict, closed=True):
    endpoint_arn: NotRequired["capo_s3outposts.types.endpoint_arn.EndpointArn"]
    """<p>The Amazon Resource Name (ARN) of the endpoint.</p>"""
    outposts_id: NotRequired["capo_s3outposts.types.outpost_id.OutpostId"]
    """<p>The ID of the Outposts.</p>"""
    cidr_block: NotRequired["capo_s3outposts.types.cidr_block.CidrBlock"]
    """<p>The VPC CIDR committed by this endpoint.</p>"""
    status: NotRequired["capo_s3outposts.types.endpoint_status.EndpointStatus"]
    """<p>The status of the endpoint.</p>"""
    creation_time: NotRequired["capo_s3outposts.types.creation_time.CreationTime"]
    """<p>The time the endpoint was created.</p>"""
    network_interfaces: NotRequired[
        "capo_s3outposts.types.network_interfaces.NetworkInterfaces"
    ]
    """<p>The network interface of the endpoint.</p>"""
    vpc_id: NotRequired["capo_s3outposts.types.vpc_id.VpcId"]
    """<p>The ID of the VPC used for the endpoint.</p>"""
    subnet_id: NotRequired["capo_s3outposts.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet used for the endpoint.</p>"""
    security_group_id: NotRequired[
        "capo_s3outposts.types.security_group_id.SecurityGroupId"
    ]
    """<p>The ID of the security group used for the endpoint.</p>"""
    access_type: NotRequired[
        "capo_s3outposts.types.endpoint_access_type.EndpointAccessType"
    ]
    """<p>The type of connectivity used to access the Amazon S3 on Outposts endpoint.</p>"""
    customer_owned_ipv4_pool: NotRequired[
        "capo_s3outposts.types.customer_owned_ipv4_pool.CustomerOwnedIpv4Pool"
    ]
    """<p>The ID of the customer-owned IPv4 address pool used for the endpoint.</p>"""
    failed_reason: NotRequired["capo_s3outposts.types.failed_reason.FailedReason"]
    """<p>The failure reason, if any, for a create or delete endpoint operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    if data.get("EndpointArn") is not None:
        out["endpoint_arn"] = data["EndpointArn"]
    if data.get("OutpostsId") is not None:
        out["outposts_id"] = data["OutpostsId"]
    if data.get("CidrBlock") is not None:
        out["cidr_block"] = data["CidrBlock"]
    if data.get("Status") is not None:
        import capo_s3outposts.types.endpoint_status

        out["status"] = capo_s3outposts.types.endpoint_status._deserialize_json(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_s3outposts.types.creation_time

        out["creation_time"] = capo_s3outposts.types.creation_time._deserialize_json(
            data["CreationTime"]
        )
    if data.get("NetworkInterfaces") is not None:
        import capo_s3outposts.types.network_interfaces

        out["network_interfaces"] = (
            capo_s3outposts.types.network_interfaces._deserialize_json(
                data["NetworkInterfaces"]
            )
        )
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    if data.get("SecurityGroupId") is not None:
        out["security_group_id"] = data["SecurityGroupId"]
    if data.get("AccessType") is not None:
        import capo_s3outposts.types.endpoint_access_type

        out["access_type"] = (
            capo_s3outposts.types.endpoint_access_type._deserialize_json(
                data["AccessType"]
            )
        )
    if data.get("CustomerOwnedIpv4Pool") is not None:
        out["customer_owned_ipv4_pool"] = data["CustomerOwnedIpv4Pool"]
    if data.get("FailedReason") is not None:
        import capo_s3outposts.types.failed_reason

        out["failed_reason"] = capo_s3outposts.types.failed_reason._deserialize_json(
            data["FailedReason"]
        )
    return out
