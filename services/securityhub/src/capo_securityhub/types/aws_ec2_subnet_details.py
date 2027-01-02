"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2SubnetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.integer
    import capo_securityhub.types.ipv6_cidr_block_association_list
    import capo_securityhub.types.non_empty_string


class AwsEc2SubnetDetails(TypedDict, closed=True):
    assign_ipv6_address_on_creation: NotRequired[
        "capo_securityhub.types.boolean.Boolean"
    ]
    """<p>Whether to assign an IPV6 address to a network interface that is created in this subnet.</p>"""
    availability_zone: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Availability Zone for the subnet.</p>"""
    availability_zone_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the Availability Zone for the subnet.</p>"""
    available_ip_address_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of available IPV4 addresses in the subnet. Does not include addresses for stopped instances.</p>"""
    cidr_block: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The IPV4 CIDR block that is assigned to the subnet.</p>"""
    default_for_az: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether this subnet is the default subnet for the Availability Zone.</p>"""
    map_public_ip_on_launch: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether instances in this subnet receive a public IP address.</p>"""
    owner_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the Amazon Web Services account that owns the subnet.</p>"""
    state: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The current state of the subnet. Valid values are <code>available</code> or <code>pending</code>.</p>"""
    subnet_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the subnet.</p>"""
    subnet_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the subnet.</p>"""
    vpc_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the VPC that contains the subnet.</p>"""
    ipv6_cidr_block_association_set: NotRequired[
        "capo_securityhub.types.ipv6_cidr_block_association_list.Ipv6CidrBlockAssociationList"
    ]
    """<p>The IPV6 CIDR blocks that are associated with the subnet.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2SubnetDetails) -> dict:
    out: dict = {}
    if "assign_ipv6_address_on_creation" in value:
        out["AssignIpv6AddressOnCreation"] = value["assign_ipv6_address_on_creation"]
    if "availability_zone" in value:
        out["AvailabilityZone"] = value["availability_zone"]
    if "availability_zone_id" in value:
        out["AvailabilityZoneId"] = value["availability_zone_id"]
    if "available_ip_address_count" in value:
        out["AvailableIpAddressCount"] = value["available_ip_address_count"]
    if "cidr_block" in value:
        out["CidrBlock"] = value["cidr_block"]
    if "default_for_az" in value:
        out["DefaultForAz"] = value["default_for_az"]
    if "map_public_ip_on_launch" in value:
        out["MapPublicIpOnLaunch"] = value["map_public_ip_on_launch"]
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
    if "state" in value:
        out["State"] = value["state"]
    if "subnet_arn" in value:
        out["SubnetArn"] = value["subnet_arn"]
    if "subnet_id" in value:
        out["SubnetId"] = value["subnet_id"]
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "ipv6_cidr_block_association_set" in value:
        import capo_securityhub.types.ipv6_cidr_block_association_list

        out["Ipv6CidrBlockAssociationSet"] = (
            capo_securityhub.types.ipv6_cidr_block_association_list._serialize_json(
                value["ipv6_cidr_block_association_set"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsEc2SubnetDetails:
    out: AwsEc2SubnetDetails = {}  # type: ignore[typeddict-item]
    if data.get("AssignIpv6AddressOnCreation") is not None:
        out["assign_ipv6_address_on_creation"] = data["AssignIpv6AddressOnCreation"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("AvailableIpAddressCount") is not None:
        out["available_ip_address_count"] = data["AvailableIpAddressCount"]
    if data.get("CidrBlock") is not None:
        out["cidr_block"] = data["CidrBlock"]
    if data.get("DefaultForAz") is not None:
        out["default_for_az"] = data["DefaultForAz"]
    if data.get("MapPublicIpOnLaunch") is not None:
        out["map_public_ip_on_launch"] = data["MapPublicIpOnLaunch"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("SubnetArn") is not None:
        out["subnet_arn"] = data["SubnetArn"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Ipv6CidrBlockAssociationSet") is not None:
        import capo_securityhub.types.ipv6_cidr_block_association_list

        out["ipv6_cidr_block_association_set"] = (
            capo_securityhub.types.ipv6_cidr_block_association_list._deserialize_json(
                data["Ipv6CidrBlockAssociationSet"]
            )
        )
    return out
