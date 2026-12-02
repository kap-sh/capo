"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateSseConnectAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.sse_connect_arn
    import capo_networkmanager.types.tag_list


class CreateSseConnectAttachmentRequest(TypedDict, closed=True):
    core_network_id: "capo_networkmanager.types.core_network_id.CoreNetworkId"
    """<p>The ID of the core network to attach to the SSE connect.</p>"""
    sse_connect_arn: "capo_networkmanager.types.sse_connect_arn.SseConnectArn"
    """<p>The ARN of the SSE connect.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags to apply to the attachment.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the operation returns the result of the original request instead of creating another resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSseConnectAttachmentRequest) -> dict:
    out: dict = {}
    out["CoreNetworkId"] = value["core_network_id"]
    out["SseConnectArn"] = value["sse_connect_arn"]
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list.serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateSseConnectAttachmentRequest:
    out: CreateSseConnectAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    else:
        out["core_network_id"] = ""
    if data.get("SseConnectArn") is not None:
        out["sse_connect_arn"] = data["SseConnectArn"]
    else:
        out["sse_connect_arn"] = ""
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list.deserialize_json(data["Tags"])
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
