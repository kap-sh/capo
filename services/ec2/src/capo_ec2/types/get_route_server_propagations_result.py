"""Generated from Smithy shape ``com.amazonaws.ec2#GetRouteServerPropagationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_propagations_list


class GetRouteServerPropagationsResult(TypedDict, closed=True):
    route_server_propagations: NotRequired[
        "capo_ec2.types.route_server_propagations_list.RouteServerPropagationsList"
    ]
    """<p>Information about the route propagations for the specified route server.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetRouteServerPropagationsResult:
    out: GetRouteServerPropagationsResult = {}  # type: ignore[typeddict-item]
    child_route_server_propagations = el.find("routeServerPropagationSet")
    if child_route_server_propagations is not None:
        import capo_ec2.types.route_server_propagations_list

        out["route_server_propagations"] = (
            capo_ec2.types.route_server_propagations_list._deserialize_ec2_query(
                child_route_server_propagations
            )
        )
    return out
