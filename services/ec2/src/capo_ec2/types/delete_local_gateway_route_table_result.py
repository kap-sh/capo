"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLocalGatewayRouteTableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.local_gateway_route_table


class DeleteLocalGatewayRouteTableResult(TypedDict, closed=True):
    local_gateway_route_table: NotRequired[
        "capo_ec2.types.local_gateway_route_table.LocalGatewayRouteTable"
    ]
    """<p>Information about the local gateway route table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteLocalGatewayRouteTableResult:
    out: DeleteLocalGatewayRouteTableResult = {}  # type: ignore[typeddict-item]
    child_local_gateway_route_table = el.find("localGatewayRouteTable")
    if child_local_gateway_route_table is not None:
        import capo_ec2.types.local_gateway_route_table

        out["local_gateway_route_table"] = (
            capo_ec2.types.local_gateway_route_table._deserialize_ec2_query(
                child_local_gateway_route_table
            )
        )
    return out
