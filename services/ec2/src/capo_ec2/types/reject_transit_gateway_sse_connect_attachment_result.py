"""Generated from Smithy shape ``com.amazonaws.ec2#RejectTransitGatewaySseConnectAttachmentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_attachment


class RejectTransitGatewaySseConnectAttachmentResult(TypedDict, closed=True):
    transit_gateway_attachment: NotRequired[
        "capo_ec2.types.transit_gateway_attachment.TransitGatewayAttachment"
    ]
    """<p>The SSE Connect attachment that you rejected, including its state.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: RejectTransitGatewaySseConnectAttachmentResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "transit_gateway_attachment" in value:
        import capo_ec2.types.transit_gateway_attachment

        capo_ec2.types.transit_gateway_attachment.serialize_ec2_query(
            value["transit_gateway_attachment"],
            pairs,
            f"{key_prefix}TransitGatewayAttachment",
        )


def deserialize_ec2_query(
    el: Element,
) -> RejectTransitGatewaySseConnectAttachmentResult:
    out: RejectTransitGatewaySseConnectAttachmentResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_attachment = el.find("transitGatewayAttachment")
    if child_transit_gateway_attachment is not None:
        import capo_ec2.types.transit_gateway_attachment

        out["transit_gateway_attachment"] = (
            capo_ec2.types.transit_gateway_attachment.deserialize_ec2_query(
                child_transit_gateway_attachment
            )
        )
    return out
