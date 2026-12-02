"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteRibEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_announcement_target
    import capo_ec2.types.virtual_edge_network_gateway_route_border_scope
    import capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason
    import capo_ec2.types.virtual_edge_network_gateway_route_internet_scope
    import capo_ec2.types.virtual_edge_network_gateway_route_origin
    import capo_ec2.types.virtual_edge_network_gateway_route_preference
    import capo_ec2.types.virtual_edge_network_gateway_route_status
    import capo_ec2.types.virtual_edge_network_gateway_route_target_list
    import capo_ec2.types.virtual_edge_network_gateway_route_target_type


class VirtualEdgeNetworkGatewayRouteRibEntry(TypedDict, closed=True):
    ipv4_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block used for the destination match.</p>"""
    ipv6_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block used for the destination match.</p>"""
    target_type: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_type.VirtualEdgeNetworkGatewayRouteTargetType"
    ]
    """<p>The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:</p> <ul> <li> <p> <code>blackhole</code> – Drops matching traffic.</p> </li> <li> <p> <code>internet</code> – Forwards matching traffic to the internet.</p> </li> <li> <p> <code>subnet</code> – Forwards matching traffic to a secondary subnet.</p> </li> </ul>"""
    targets: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_list.VirtualEdgeNetworkGatewayRouteTargetList"
    ]
    """<p>The targets that the route forwards traffic to. A target is one of the following:</p> <ul> <li> <p>A blackhole, which drops the traffic.</p> </li> <li> <p>An IP address.</p> </li> <li> <p>A secondary subnet.</p> </li> <li> <p>The internet.</p> </li> </ul>"""
    announcement_target: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_announcement_target.VirtualEdgeNetworkGatewayRouteAnnouncementTarget"
    ]
    """<p>The highest target to which the route is announced. <code>local</code> announces the route within the virtual edge network only. <code>aws-global-network</code> also announces it to the Amazon Web Services global network. <code>internet</code> also announces it to the internet.</p>"""
    border_scope: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_border_scope.VirtualEdgeNetworkGatewayRouteBorderScope"
    ]
    """<p>The scope of the route announcement on the Amazon Web Services network. <code>region</code> announces it within the edge location's Amazon Web Services Region. <code>continental</code> announces it within the edge location's continent. <code>global</code> announces it worldwide.</p>"""
    internet_scope: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_internet_scope.VirtualEdgeNetworkGatewayRouteInternetScope"
    ]
    """<p>The scope of the route announcement on the internet. <code>city</code> announces it to the internet from the edge location's metro only.</p>"""
    prepend_count: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The number of times the AS path is prepended for the route, from 1 to 3. The value is 0 for blackhole routes.</p>"""
    route_preference: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_preference.VirtualEdgeNetworkGatewayRoutePreference"
    ]
    """<p>The route preference of the route.</p>"""
    origin: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_origin.VirtualEdgeNetworkGatewayRouteOrigin"
    ]
    """<p>The origin of the route. Valid values:</p> <ul> <li> <p> <code>create-virtual-edge-network-gateway-route</code> – A static route.</p> </li> <li> <p> <code>route-server-peer-endpoint-1</code> – A route learned from a route server peer on route server endpoint 1.</p> </li> <li> <p> <code>route-server-peer-endpoint-2</code> – A route learned from a route server peer on route server endpoint 2.</p> </li> </ul>"""
    status: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_status.VirtualEdgeNetworkGatewayRouteStatus"
    ]
    """<p>The status of a route learned from a route server peer. Valid values:</p> <ul> <li> <p> <code>active</code> – Both route server endpoints report the same route.</p> </li> <li> <p> <code>mismatch</code> – Only one route server endpoint reports the route, or the endpoints report different versions of it.</p> </li> </ul> <p>Static routes don't have a status.</p>"""
    as_path_length: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The length of the BGP AS path of the route.</p>"""
    med: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The BGP multi-exit discriminator (MED) of the route.</p>"""
    local_pref: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The BGP local preference of the route.</p>"""
    mtu: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The maximum transmission unit (MTU), in bytes, for the route.</p>"""
    filtered: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the route is filtered out of the forwarding information base (FIB).</p>"""
    filtered_reason: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason.VirtualEdgeNetworkGatewayRouteFilteredReason"
    ]
    """<p>The reason that the route is filtered out of the FIB.</p> <ul> <li> <p> <code>another-route-preferred</code> – BGP best-path selection prefers another route for the same prefix (higher local preference, shorter AS path, or lower MED).</p> </li> <li> <p> <code>bogon-or-martian</code> – The route is for a bogon or martian prefix (an address range that shouldn't appear on the public internet) and is announced beyond the virtual edge network. Bogon prefixes include 0.0.0.0/0, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.0.2.0/24, 192.168.0.0/16, 198.51.100.0/24, 203.0.113.0/24, 240.0.0.0/4, ::/0, 2001:db8::/32, and fc00::/7.</p> </li> <li> <p> <code>dampened</code> – The route is suppressed because it was repeatedly announced and withdrawn.</p> </li> <li> <p> <code>internal-error</code> – The route is filtered because of an internal error.</p> </li> <li> <p> <code>invalid-prepend-value</code> – The AS path prepend value is invalid. The prepend value must be between 1 and 3.</p> </li> <li> <p> <code>invalid-scope-community-value</code> – The route carries a community with ASN 16509 and an unsupported function or value, or a public prefix doesn't carry an announcement community. The supported announcement communities are <code>16509:1:1000000</code>, <code>16509:1:2100000</code>, <code>16509:1:2200000</code>, <code>16509:1:2300000</code>, <code>16509:1:3110000</code>, <code>16509:1:3210000</code>, and <code>16509:1:3310000</code>.</p> </li> <li> <p> <code>prefix-length-exceeded</code> – The route is more specific than the maximum prefix length of the route filter or the maximum prefix length for its announcement target. The maximum prefix length for IPv4 is /32 for <code>local</code>, /28 for <code>aws-global-network</code>, and /24 for <code>internet</code>. For IPv6, the maximum prefix length is /128 for <code>local</code>, /64 for <code>aws-global-network</code>, and /48 for <code>internet</code>.</p> </li> <li> <p> <code>prefix-limit-exceeded</code> – The secondary network has reached the maximum number of routes learned from route server peers for the announcement target.</p> </li> <li> <p> <code>prefix-not-allowed</code> – The route is for a public prefix that isn't covered by an allowed advertisement of the virtual edge network gateway.</p> </li> <li> <p> <code>private-prefix-requires-community</code> – The route is for a private prefix and isn't limited to the virtual edge network. Private prefixes are 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, and 100.64.0.0/10 for IPv4, and unique local address prefixes in fd00::/8 outside fd00::/16 for IPv6. A private prefix must carry the <code>NO_EXPORT</code> community, the blackhole community <code>65535:666</code>, or the community <code>16509:1:1000000</code>.</p> </li> <li> <p> <code>route-propagation-disabled</code> – Route propagation is disabled for the route table association.</p> </li> <li> <p> <code>transit-violation</code> – A prefix learned from Direct Connect is re-advertised beyond the virtual edge network.</p> </li> </ul>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteRibEntry,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ipv4_destination_cidr_block" in value:
        pairs.append(
            (
                f"{key_prefix}Ipv4DestinationCidrBlock",
                str(value["ipv4_destination_cidr_block"]),
            )
        )
    if "ipv6_destination_cidr_block" in value:
        pairs.append(
            (
                f"{key_prefix}Ipv6DestinationCidrBlock",
                str(value["ipv6_destination_cidr_block"]),
            )
        )
    if "target_type" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_type

        capo_ec2.types.virtual_edge_network_gateway_route_target_type.serialize_ec2_query(
            value["target_type"], pairs, f"{key_prefix}TargetType"
        )
    if "targets" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_list

        capo_ec2.types.virtual_edge_network_gateway_route_target_list.serialize_ec2_query(
            value["targets"], pairs, f"{key_prefix}TargetSet"
        )
    if "announcement_target" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_announcement_target

        capo_ec2.types.virtual_edge_network_gateway_route_announcement_target.serialize_ec2_query(
            value["announcement_target"], pairs, f"{key_prefix}AnnouncementTarget"
        )
    if "border_scope" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_border_scope

        capo_ec2.types.virtual_edge_network_gateway_route_border_scope.serialize_ec2_query(
            value["border_scope"], pairs, f"{key_prefix}BorderScope"
        )
    if "internet_scope" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_internet_scope

        capo_ec2.types.virtual_edge_network_gateway_route_internet_scope.serialize_ec2_query(
            value["internet_scope"], pairs, f"{key_prefix}InternetScope"
        )
    if "prepend_count" in value:
        pairs.append((f"{key_prefix}PrependCount", str(value["prepend_count"])))
    if "route_preference" in value:
        pairs.append((f"{key_prefix}RoutePreference", str(value["route_preference"])))
    if "origin" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_origin

        capo_ec2.types.virtual_edge_network_gateway_route_origin.serialize_ec2_query(
            value["origin"], pairs, f"{key_prefix}Origin"
        )
    if "status" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_status

        capo_ec2.types.virtual_edge_network_gateway_route_status.serialize_ec2_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "as_path_length" in value:
        pairs.append((f"{key_prefix}AsPathLength", str(value["as_path_length"])))
    if "med" in value:
        pairs.append((f"{key_prefix}Med", str(value["med"])))
    if "local_pref" in value:
        pairs.append((f"{key_prefix}LocalPref", str(value["local_pref"])))
    if "mtu" in value:
        pairs.append((f"{key_prefix}Mtu", str(value["mtu"])))
    if "filtered" in value:
        pairs.append(
            (f"{key_prefix}Filtered", "true" if value["filtered"] else "false")
        )
    if "filtered_reason" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason

        capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason.serialize_ec2_query(
            value["filtered_reason"], pairs, f"{key_prefix}FilteredReason"
        )


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteRibEntry:
    out: VirtualEdgeNetworkGatewayRouteRibEntry = {}  # type: ignore[typeddict-item]
    child_ipv4_destination_cidr_block = el.find("ipv4DestinationCidrBlock")
    if child_ipv4_destination_cidr_block is not None:
        out["ipv4_destination_cidr_block"] = str(
            child_ipv4_destination_cidr_block.text or ""
        )
    child_ipv6_destination_cidr_block = el.find("ipv6DestinationCidrBlock")
    if child_ipv6_destination_cidr_block is not None:
        out["ipv6_destination_cidr_block"] = str(
            child_ipv6_destination_cidr_block.text or ""
        )
    child_target_type = el.find("targetType")
    if child_target_type is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_type

        out["target_type"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_type.deserialize_ec2_query(
                child_target_type
            )
        )
    child_targets = el.find("targetSet")
    if child_targets is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_list

        out["targets"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_list.deserialize_ec2_query(
                child_targets
            )
        )
    child_announcement_target = el.find("announcementTarget")
    if child_announcement_target is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_announcement_target

        out["announcement_target"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_announcement_target.deserialize_ec2_query(
                child_announcement_target
            )
        )
    child_border_scope = el.find("borderScope")
    if child_border_scope is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_border_scope

        out["border_scope"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_border_scope.deserialize_ec2_query(
                child_border_scope
            )
        )
    child_internet_scope = el.find("internetScope")
    if child_internet_scope is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_internet_scope

        out["internet_scope"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_internet_scope.deserialize_ec2_query(
                child_internet_scope
            )
        )
    child_prepend_count = el.find("prependCount")
    if child_prepend_count is not None:
        out["prepend_count"] = int(child_prepend_count.text or "")
    child_route_preference = el.find("routePreference")
    if child_route_preference is not None:
        out["route_preference"] = int(child_route_preference.text or "")
    child_origin = el.find("origin")
    if child_origin is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_origin

        out["origin"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_origin.deserialize_ec2_query(
                child_origin
            )
        )
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_status

        out["status"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_status.deserialize_ec2_query(
                child_status
            )
        )
    child_as_path_length = el.find("asPathLength")
    if child_as_path_length is not None:
        out["as_path_length"] = int(child_as_path_length.text or "")
    child_med = el.find("med")
    if child_med is not None:
        out["med"] = int(child_med.text or "")
    child_local_pref = el.find("localPref")
    if child_local_pref is not None:
        out["local_pref"] = int(child_local_pref.text or "")
    child_mtu = el.find("mtu")
    if child_mtu is not None:
        out["mtu"] = int(child_mtu.text or "")
    child_filtered = el.find("filtered")
    if child_filtered is not None:
        out["filtered"] = (child_filtered.text or "").lower() == "true"
    child_filtered_reason = el.find("filteredReason")
    if child_filtered_reason is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason

        out["filtered_reason"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_filtered_reason.deserialize_ec2_query(
                child_filtered_reason
            )
        )
    return out
