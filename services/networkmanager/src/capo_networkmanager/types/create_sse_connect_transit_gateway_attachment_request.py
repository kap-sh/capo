"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateSseConnectTransitGatewayAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.tag_list
    import capo_networkmanager.types.transit_gateway_arn


class CreateSseConnectTransitGatewayAttachmentRequest(TypedDict, closed=True):
    sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId"
    """<p>The ID of the SSE connect.</p>"""
    transit_gateway_arn: (
        "capo_networkmanager.types.transit_gateway_arn.TransitGatewayArn"
    )
    """<p>The ARN of the transit gateway to attach.</p>"""
    dry_run: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags to apply to the attachment.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSseConnectTransitGatewayAttachmentRequest) -> dict:
    out: dict = {}
    out["SseConnectId"] = value["sse_connect_id"]
    out["TransitGatewayArn"] = value["transit_gateway_arn"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list.serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateSseConnectTransitGatewayAttachmentRequest:
    out: CreateSseConnectTransitGatewayAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    else:
        out["sse_connect_id"] = ""
    if data.get("TransitGatewayArn") is not None:
        out["transit_gateway_arn"] = data["TransitGatewayArn"]
    else:
        out["transit_gateway_arn"] = ""
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list.deserialize_json(data["Tags"])
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
