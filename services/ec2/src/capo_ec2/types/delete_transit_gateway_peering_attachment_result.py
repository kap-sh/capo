"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTransitGatewayPeeringAttachmentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_peering_attachment


class DeleteTransitGatewayPeeringAttachmentResult(TypedDict, closed=True):
    transit_gateway_peering_attachment: NotRequired[
        "capo_ec2.types.transit_gateway_peering_attachment.TransitGatewayPeeringAttachment"
    ]
    """<p>The transit gateway peering attachment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteTransitGatewayPeeringAttachmentResult:
    out: DeleteTransitGatewayPeeringAttachmentResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_peering_attachment = el.find(
        "transitGatewayPeeringAttachment"
    )
    if child_transit_gateway_peering_attachment is not None:
        import capo_ec2.types.transit_gateway_peering_attachment

        out["transit_gateway_peering_attachment"] = (
            capo_ec2.types.transit_gateway_peering_attachment._deserialize_ec2_query(
                child_transit_gateway_peering_attachment
            )
        )
    return out
