"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayPeering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.peering
    import capo_networkmanager.types.transit_gateway_arn
    import capo_networkmanager.types.transit_gateway_peering_attachment_id


class TransitGatewayPeering(TypedDict, closed=True):
    peering: NotRequired["capo_networkmanager.types.peering.Peering"]
    """<p>Describes a transit gateway peer connection.</p>"""
    transit_gateway_arn: NotRequired[
        "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
    ]
    """<p>The ARN of the transit gateway.</p>"""
    transit_gateway_peering_attachment_id: NotRequired[
        "capo_networkmanager.types.transit_gateway_peering_attachment_id.TransitGatewayPeeringAttachmentId"
    ]
    """<p>The ID of the transit gateway peering attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransitGatewayPeering:
    out: TransitGatewayPeering = {}  # type: ignore[typeddict-item]
    if data.get("Peering") is not None:
        import capo_networkmanager.types.peering

        out["peering"] = capo_networkmanager.types.peering._deserialize_json(
            data["Peering"]
        )
    if data.get("TransitGatewayArn") is not None:
        out["transit_gateway_arn"] = data["TransitGatewayArn"]
    if data.get("TransitGatewayPeeringAttachmentId") is not None:
        out["transit_gateway_peering_attachment_id"] = data[
            "TransitGatewayPeeringAttachmentId"
        ]
    return out
