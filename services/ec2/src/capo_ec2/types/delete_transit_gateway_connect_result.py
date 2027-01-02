"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTransitGatewayConnectResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_connect


class DeleteTransitGatewayConnectResult(TypedDict, closed=True):
    transit_gateway_connect: NotRequired[
        "capo_ec2.types.transit_gateway_connect.TransitGatewayConnect"
    ]
    """<p>Information about the deleted Connect attachment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteTransitGatewayConnectResult:
    out: DeleteTransitGatewayConnectResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_connect = el.find("transitGatewayConnect")
    if child_transit_gateway_connect is not None:
        import capo_ec2.types.transit_gateway_connect

        out["transit_gateway_connect"] = (
            capo_ec2.types.transit_gateway_connect._deserialize_ec2_query(
                child_transit_gateway_connect
            )
        )
    return out
