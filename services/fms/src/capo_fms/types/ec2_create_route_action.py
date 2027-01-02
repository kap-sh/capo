"""Generated from Smithy shape ``com.amazonaws.fms#EC2CreateRouteAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_fms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_fms.types.action_target
    import capo_fms.types.cidr
    import capo_fms.types.length_bounded_string
    import capo_fms.types.resource_id


class EC2CreateRouteAction(TypedDict, closed=True):
    description: NotRequired["capo_fms.types.length_bounded_string.LengthBoundedString"]
    """<p>A description of CreateRoute action in Amazon EC2.</p>"""
    destination_cidr_block: NotRequired["capo_fms.types.cidr.CIDR"]
    """<p>Information about the IPv4 CIDR address block used for the destination match.</p>"""
    destination_prefix_list_id: NotRequired["capo_fms.types.resource_id.ResourceId"]
    """<p>Information about the ID of a prefix list used for the destination match.</p>"""
    destination_ipv6_cidr_block: NotRequired["capo_fms.types.cidr.CIDR"]
    """<p>Information about the IPv6 CIDR block destination.</p>"""
    vpc_endpoint_id: NotRequired["capo_fms.types.action_target.ActionTarget"]
    """<p>Information about the ID of a VPC endpoint. Supported for Gateway Load Balancer endpoints only.</p>"""
    gateway_id: NotRequired["capo_fms.types.action_target.ActionTarget"]
    """<p>Information about the ID of an internet gateway or virtual private gateway attached to your VPC.</p>"""
    route_table_id: "capo_fms.types.action_target.ActionTarget"
    """<p>Information about the ID of the route table for the route.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EC2CreateRouteAction:
    out: EC2CreateRouteAction = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DestinationCidrBlock") is not None:
        out["destination_cidr_block"] = data["DestinationCidrBlock"]
    if data.get("DestinationPrefixListId") is not None:
        out["destination_prefix_list_id"] = data["DestinationPrefixListId"]
    if data.get("DestinationIpv6CidrBlock") is not None:
        out["destination_ipv6_cidr_block"] = data["DestinationIpv6CidrBlock"]
    if data.get("VpcEndpointId") is not None:
        import capo_fms.types.action_target

        out["vpc_endpoint_id"] = capo_fms.types.action_target._deserialize_aws_json_1_1(
            data["VpcEndpointId"]
        )
    if data.get("GatewayId") is not None:
        import capo_fms.types.action_target

        out["gateway_id"] = capo_fms.types.action_target._deserialize_aws_json_1_1(
            data["GatewayId"]
        )
    if data.get("RouteTableId") is not None:
        import capo_fms.types.action_target

        out["route_table_id"] = capo_fms.types.action_target._deserialize_aws_json_1_1(
            data["RouteTableId"]
        )
    else:
        raise DeserializationError("EC2CreateRouteAction.route_table_id required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EC2CreateRouteAction:
    out: EC2CreateRouteAction = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DestinationCidrBlock") is not None:
        out["destination_cidr_block"] = data["DestinationCidrBlock"]
    if data.get("DestinationPrefixListId") is not None:
        out["destination_prefix_list_id"] = data["DestinationPrefixListId"]
    if data.get("DestinationIpv6CidrBlock") is not None:
        out["destination_ipv6_cidr_block"] = data["DestinationIpv6CidrBlock"]
    if data.get("VpcEndpointId") is not None:
        import capo_fms.types.action_target

        out["vpc_endpoint_id"] = capo_fms.types.action_target._deserialize_cbor(
            data["VpcEndpointId"]
        )
    if data.get("GatewayId") is not None:
        import capo_fms.types.action_target

        out["gateway_id"] = capo_fms.types.action_target._deserialize_cbor(
            data["GatewayId"]
        )
    if data.get("RouteTableId") is not None:
        import capo_fms.types.action_target

        out["route_table_id"] = capo_fms.types.action_target._deserialize_cbor(
            data["RouteTableId"]
        )
    else:
        raise DeserializationError("EC2CreateRouteAction.route_table_id required")
    return out
