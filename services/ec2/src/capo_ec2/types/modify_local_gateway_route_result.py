"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyLocalGatewayRouteResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route


class ModifyLocalGatewayRouteResult(TypedDict, closed=True):
    route: NotRequired["capo_ec2.types.local_gateway_route.LocalGatewayRoute"]
    """<p>Information about the local gateway route table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyLocalGatewayRouteResult:
    out: ModifyLocalGatewayRouteResult = {}  # type: ignore[typeddict-item]
    child_route = el.find("route")
    if child_route is not None:
        import capo_ec2.types.local_gateway_route

        out["route"] = capo_ec2.types.local_gateway_route._deserialize_ec2_query(
            child_route
        )
    return out
