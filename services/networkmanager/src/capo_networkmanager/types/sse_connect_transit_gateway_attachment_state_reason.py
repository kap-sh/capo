"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectTransitGatewayAttachmentStateReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.server_side_string
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code


class SseConnectTransitGatewayAttachmentStateReason(TypedDict, closed=True):
    code: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code.SseConnectTransitGatewayAttachmentStateReasonCode"
    ]
    """<p>The reason code. <code>TRANSIT_GATEWAY_OWNER_REJECTED</code> means that the transit gateway owner rejected the attachment.</p>"""
    message: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>A message that describes the reason for the state.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectTransitGatewayAttachmentStateReason) -> dict:
    out: dict = {}
    if "code" in value:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code

        out["Code"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code.serialize_json(
                value["code"]
            )
        )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> SseConnectTransitGatewayAttachmentStateReason:
    out: SseConnectTransitGatewayAttachmentStateReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code

        out["code"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_state_reason_code.deserialize_json(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
