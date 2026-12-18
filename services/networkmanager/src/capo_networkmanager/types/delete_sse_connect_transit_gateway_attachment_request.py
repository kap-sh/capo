"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteSseConnectTransitGatewayAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_id


class DeleteSseConnectTransitGatewayAttachmentRequest(TypedDict, closed=True):
    sse_connect_transit_gateway_attachment_id: "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId"
    """<p>The ID of the SSE connect transit gateway attachment to delete.</p>"""
    dry_run: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteSseConnectTransitGatewayAttachmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteSseConnectTransitGatewayAttachmentRequest:
    out: DeleteSseConnectTransitGatewayAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachmentId") is not None:
        out["sse_connect_transit_gateway_attachment_id"] = data[
            "SseConnectTransitGatewayAttachmentId"
        ]
    else:
        out["sse_connect_transit_gateway_attachment_id"] = ""
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    return out
