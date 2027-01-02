"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyRouteServerResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.route_server


class ModifyRouteServerResult(TypedDict, closed=True):
    route_server: NotRequired["capo_ec2.types.route_server.RouteServer"]
    """<p>Information about the modified route server.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyRouteServerResult:
    out: ModifyRouteServerResult = {}  # type: ignore[typeddict-item]
    child_route_server = el.find("routeServer")
    if child_route_server is not None:
        import capo_ec2.types.route_server

        out["route_server"] = capo_ec2.types.route_server._deserialize_ec2_query(
            child_route_server
        )
    return out
