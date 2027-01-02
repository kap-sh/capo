"""Generated from Smithy shape ``com.amazonaws.ec2#DisableRouteServerPropagationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server_propagation


class DisableRouteServerPropagationResult(TypedDict, closed=True):
    route_server_propagation: NotRequired[
        "capo_ec2.types.route_server_propagation.RouteServerPropagation"
    ]
    """<p>Information about the disabled route server propagation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisableRouteServerPropagationResult:
    out: DisableRouteServerPropagationResult = {}  # type: ignore[typeddict-item]
    child_route_server_propagation = el.find("routeServerPropagation")
    if child_route_server_propagation is not None:
        import capo_ec2.types.route_server_propagation

        out["route_server_propagation"] = (
            capo_ec2.types.route_server_propagation._deserialize_ec2_query(
                child_route_server_propagation
            )
        )
    return out
