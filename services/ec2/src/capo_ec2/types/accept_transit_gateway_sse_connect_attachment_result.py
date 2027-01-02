"""Generated from Smithy shape ``com.amazonaws.ec2#AcceptTransitGatewaySseConnectAttachmentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_attachment


class AcceptTransitGatewaySseConnectAttachmentResult(TypedDict, closed=True):
    transit_gateway_attachment: NotRequired[
        "capo_ec2.types.transit_gateway_attachment.TransitGatewayAttachment"
    ]
    """<p>The SSE Connect attachment that you accepted, including its state.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> AcceptTransitGatewaySseConnectAttachmentResult:
    out: AcceptTransitGatewaySseConnectAttachmentResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_attachment = el.find("transitGatewayAttachment")
    if child_transit_gateway_attachment is not None:
        import capo_ec2.types.transit_gateway_attachment

        out["transit_gateway_attachment"] = (
            capo_ec2.types.transit_gateway_attachment._deserialize_ec2_query(
                child_transit_gateway_attachment
            )
        )
    return out
