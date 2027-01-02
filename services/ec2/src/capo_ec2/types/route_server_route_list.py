"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_route

RouteServerRouteList: TypeAlias = list[
    "capo_ec2.types.route_server_route.RouteServerRoute"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteServerRouteList:
    import capo_ec2.types.route_server_route

    out: RouteServerRouteList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.route_server_route._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RouteServerRouteList:
    import capo_ec2.types.route_server_route

    out: RouteServerRouteList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.route_server_route._deserialize_ec2_query(child))
    return out
