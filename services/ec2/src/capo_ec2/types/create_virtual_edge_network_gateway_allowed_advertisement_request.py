"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.ipam_pool_id
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list
    import capo_ec2.types.virtual_edge_network_gateway_id


class CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest(
    TypedDict, closed=True
):
    virtual_edge_network_gateway_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_id.VirtualEdgeNetworkGatewayId"
    ]
    """<p>The ID of the virtual edge network gateway.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_pool_id: NotRequired["capo_ec2.types.ipam_pool_id.IpamPoolId"]
    """<p>The ID of the IPAM pool that manages the CIDR block to advertise. If you specify <code>IpamPoolId</code>, you must also specify <code>Ipv4CidrBlock</code> or <code>Ipv6CidrBlock</code>.</p>"""
    ipv4_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in <code>IpamPoolId</code>, and its prefix length must be /24 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone.</p>"""
    ipv4_netmask_length: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The netmask length of the IPv4 CIDR block for Amazon to allocate. Valid values are from 28 to 30. You can't specify <code>Ipv4NetmaskLength</code> with <code>IpamPoolId</code> or a CIDR block. When you specify a netmask length, the only supported type is <code>internet</code>.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in <code>IpamPoolId</code>, and its prefix length must be /48 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone.</p>"""
    ipv6_netmask_length: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The netmask length of the IPv6 CIDR block for Amazon to allocate. Valid values are from 52 to 64. You can't specify <code>Ipv6NetmaskLength</code> with <code>IpamPoolId</code> or a CIDR block. When you specify a netmask length, the only supported type is <code>internet</code>.</p>"""
    types: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list.VirtualEdgeNetworkGatewayAllowedAdvertisementTypeList"
    ]
    """<p>The locations where the CIDR block can be advertised. <code>internet</code> also includes <code>aws-global-network</code>, so you can't specify both.</p> <p>If you specify a netmask length instead of an IPAM pool and CIDR block, the only supported type is <code>internet</code>. The type defaults to <code>internet</code> if you omit this parameter. Otherwise, you must specify at least one type.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayId",
                str(value["virtual_edge_network_gateway_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_pool_id" in value:
        pairs.append((f"{key_prefix}IpamPoolId", str(value["ipam_pool_id"])))
    if "ipv4_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv4CidrBlock", str(value["ipv4_cidr_block"])))
    if "ipv4_netmask_length" in value:
        pairs.append(
            (f"{key_prefix}Ipv4NetmaskLength", str(value["ipv4_netmask_length"]))
        )
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))
    if "ipv6_netmask_length" in value:
        pairs.append(
            (f"{key_prefix}Ipv6NetmaskLength", str(value["ipv6_netmask_length"]))
        )
    if "types" in value:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list

        capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list.serialize_ec2_query(
            value["types"], pairs, f"{key_prefix}Type"
        )


def deserialize_ec2_query(
    el: Element,
) -> CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest:
    out: CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_id = el.find("VirtualEdgeNetworkGatewayId")
    if child_virtual_edge_network_gateway_id is not None:
        out["virtual_edge_network_gateway_id"] = str(
            child_virtual_edge_network_gateway_id.text or ""
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipam_pool_id = el.find("IpamPoolId")
    if child_ipam_pool_id is not None:
        out["ipam_pool_id"] = str(child_ipam_pool_id.text or "")
    child_ipv4_cidr_block = el.find("Ipv4CidrBlock")
    if child_ipv4_cidr_block is not None:
        out["ipv4_cidr_block"] = str(child_ipv4_cidr_block.text or "")
    child_ipv4_netmask_length = el.find("Ipv4NetmaskLength")
    if child_ipv4_netmask_length is not None:
        out["ipv4_netmask_length"] = int(child_ipv4_netmask_length.text or "")
    child_ipv6_cidr_block = el.find("Ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    child_ipv6_netmask_length = el.find("Ipv6NetmaskLength")
    if child_ipv6_netmask_length is not None:
        out["ipv6_netmask_length"] = int(child_ipv6_netmask_length.text or "")
    child_types = el.find("Type")
    if child_types is not None:
        import capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list

        out["types"] = (
            capo_ec2.types.virtual_edge_network_gateway_allowed_advertisement_type_list.deserialize_ec2_query(
                child_types
            )
        )
    return out
