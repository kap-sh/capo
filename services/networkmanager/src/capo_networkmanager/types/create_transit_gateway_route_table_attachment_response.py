"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateTransitGatewayRouteTableAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_route_table_attachment


class CreateTransitGatewayRouteTableAttachmentResponse(TypedDict, closed=True):
    transit_gateway_route_table_attachment: NotRequired[
        "capo_networkmanager.types.transit_gateway_route_table_attachment.TransitGatewayRouteTableAttachment"
    ]
    """<p>The route table associated with the create transit gateway route table attachment request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTransitGatewayRouteTableAttachmentResponse:
    out: CreateTransitGatewayRouteTableAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayRouteTableAttachment") is not None:
        import capo_networkmanager.types.transit_gateway_route_table_attachment

        out["transit_gateway_route_table_attachment"] = (
            capo_networkmanager.types.transit_gateway_route_table_attachment._deserialize_json(
                data["TransitGatewayRouteTableAttachment"]
            )
        )
    return out
