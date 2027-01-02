"""Generated from Smithy shape ``com.amazonaws.ec2#VpnConnectionOptionsSpecification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_attachment_id
    import capo_ec2.types.tunnel_inside_ip_version
    import capo_ec2.types.vpn_tunnel_bandwidth
    import capo_ec2.types.vpn_tunnel_options_specifications_list


class VpnConnectionOptionsSpecification(TypedDict, closed=True):
    enable_acceleration: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicate whether to enable acceleration for the VPN connection.</p> <p>Default: <code>false</code> </p>"""
    tunnel_inside_ip_version: NotRequired[
        "capo_ec2.types.tunnel_inside_ip_version.TunnelInsideIpVersion"
    ]
    """<p>Indicate whether the VPN tunnels process IPv4 or IPv6 traffic.</p> <p>Default: <code>ipv4</code> </p>"""
    tunnel_options: NotRequired[
        "capo_ec2.types.vpn_tunnel_options_specifications_list.VpnTunnelOptionsSpecificationsList"
    ]
    """<p>The tunnel options for the VPN connection.</p>"""
    local_ipv4_network_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection.</p> <p>Default: <code>0.0.0.0/0</code> </p>"""
    remote_ipv4_network_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR on the Amazon Web Services side of the VPN connection.</p> <p>Default: <code>0.0.0.0/0</code> </p>"""
    local_ipv6_network_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection.</p> <p>Default: <code>::/0</code> </p>"""
    remote_ipv6_network_cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR on the Amazon Web Services side of the VPN connection.</p> <p>Default: <code>::/0</code> </p>"""
    outside_ip_address_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of IP address assigned to the outside interface of the customer gateway device.</p> <p>Valid values: <code>PrivateIpv4</code> | <code>PublicIpv4</code> | <code>Ipv6</code> </p> <p>Default: <code>PublicIpv4</code> </p>"""
    transport_transit_gateway_attachment_id: NotRequired[
        "capo_ec2.types.transit_gateway_attachment_id.TransitGatewayAttachmentId"
    ]
    """<p>The transit gateway attachment ID to use for the VPN tunnel.</p> <p>Required if <code>OutsideIpAddressType</code> is set to <code>PrivateIpv4</code>.</p>"""
    tunnel_bandwidth: NotRequired[
        "capo_ec2.types.vpn_tunnel_bandwidth.VpnTunnelBandwidth"
    ]
    """<p> The desired bandwidth specification for the VPN tunnel, used when creating or modifying VPN connection options to set the tunnel's throughput capacity. <code>standard</code> supports up to 1.25 Gbps per tunnel, while <code>large</code> supports up to 5 Gbps per tunnel. The default value is <code>standard</code>. Existing VPN connections without a bandwidth setting will automatically default to <code>standard</code>. </p>"""
    static_routes_only: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicate whether the VPN connection uses static routes only. If you are creating a VPN connection for a device that does not support BGP, you must specify <code>true</code>. Use <a>CreateVpnConnectionRoute</a> to create a static route.</p> <p>Default: <code>false</code> </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VpnConnectionOptionsSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enable_acceleration" in value:
        pairs.append(
            (
                f"{key_prefix}EnableAcceleration",
                "true" if value["enable_acceleration"] else "false",
            )
        )
    if "tunnel_inside_ip_version" in value:
        import capo_ec2.types.tunnel_inside_ip_version

        capo_ec2.types.tunnel_inside_ip_version._serialize_ec2_query(
            value["tunnel_inside_ip_version"],
            pairs,
            f"{key_prefix}TunnelInsideIpVersion",
        )
    if "tunnel_options" in value:
        import capo_ec2.types.vpn_tunnel_options_specifications_list

        capo_ec2.types.vpn_tunnel_options_specifications_list._serialize_ec2_query(
            value["tunnel_options"], pairs, f"{key_prefix}TunnelOptions"
        )
    if "local_ipv4_network_cidr" in value:
        pairs.append(
            (f"{key_prefix}LocalIpv4NetworkCidr", str(value["local_ipv4_network_cidr"]))
        )
    if "remote_ipv4_network_cidr" in value:
        pairs.append(
            (
                f"{key_prefix}RemoteIpv4NetworkCidr",
                str(value["remote_ipv4_network_cidr"]),
            )
        )
    if "local_ipv6_network_cidr" in value:
        pairs.append(
            (f"{key_prefix}LocalIpv6NetworkCidr", str(value["local_ipv6_network_cidr"]))
        )
    if "remote_ipv6_network_cidr" in value:
        pairs.append(
            (
                f"{key_prefix}RemoteIpv6NetworkCidr",
                str(value["remote_ipv6_network_cidr"]),
            )
        )
    if "outside_ip_address_type" in value:
        pairs.append(
            (f"{key_prefix}OutsideIpAddressType", str(value["outside_ip_address_type"]))
        )
    if "transport_transit_gateway_attachment_id" in value:
        pairs.append(
            (
                f"{key_prefix}TransportTransitGatewayAttachmentId",
                str(value["transport_transit_gateway_attachment_id"]),
            )
        )
    if "tunnel_bandwidth" in value:
        import capo_ec2.types.vpn_tunnel_bandwidth

        capo_ec2.types.vpn_tunnel_bandwidth._serialize_ec2_query(
            value["tunnel_bandwidth"], pairs, f"{key_prefix}TunnelBandwidth"
        )
    if "static_routes_only" in value:
        pairs.append(
            (
                f"{key_prefix}StaticRoutesOnly",
                "true" if value["static_routes_only"] else "false",
            )
        )


def _redact_sensitive(value: VpnConnectionOptionsSpecification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tunnel_options" in value:
        import capo_ec2.types.vpn_tunnel_options_specifications_list

        out["tunnel_options"] = (
            capo_ec2.types.vpn_tunnel_options_specifications_list._redact_sensitive(
                value["tunnel_options"]
            )
        )
    return out
