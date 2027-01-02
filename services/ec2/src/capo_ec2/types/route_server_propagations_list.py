"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPropagationsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_propagation

RouteServerPropagationsList: TypeAlias = list[
    "capo_ec2.types.route_server_propagation.RouteServerPropagation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteServerPropagationsList:
    import capo_ec2.types.route_server_propagation

    out: RouteServerPropagationsList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.route_server_propagation._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> RouteServerPropagationsList:
    import capo_ec2.types.route_server_propagation

    out: RouteServerPropagationsList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.route_server_propagation._deserialize_ec2_query(child)
        )
    return out
