"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerRouteInstallationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_route_installation_detail

RouteServerRouteInstallationDetails: TypeAlias = list[
    "capo_ec2.types.route_server_route_installation_detail.RouteServerRouteInstallationDetail"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteServerRouteInstallationDetails:
    import capo_ec2.types.route_server_route_installation_detail

    out: RouteServerRouteInstallationDetails = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.route_server_route_installation_detail._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> RouteServerRouteInstallationDetails:
    import capo_ec2.types.route_server_route_installation_detail

    out: RouteServerRouteInstallationDetails = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.route_server_route_installation_detail._deserialize_ec2_query(
                child
            )
        )
    return out
