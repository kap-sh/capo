"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter


class VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions(TypedDict, closed=True):
    route_propagation_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether routes that route server peers advertise are propagated to the forwarding information base (FIB).</p>"""
    route_filter: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter.VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilter"
    ]
    """<p>The route filter for routes that route server peers advertise.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "route_propagation_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}RoutePropagationEnabled",
                "true" if value["route_propagation_enabled"] else "false",
            )
        )
    if "route_filter" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter

        capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter.serialize_ec2_query(
            value["route_filter"], pairs, f"{key_prefix}RouteFilter"
        )


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions:
    out: VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions = {}  # type: ignore[typeddict-item]
    child_route_propagation_enabled = el.find("routePropagationEnabled")
    if child_route_propagation_enabled is not None:
        out["route_propagation_enabled"] = (
            child_route_propagation_enabled.text or ""
        ).lower() == "true"
    child_route_filter = el.find("routeFilter")
    if child_route_filter is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter

        out["route_filter"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_table_association_route_filter.deserialize_ec2_query(
                child_route_filter
            )
        )
    return out
