"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateSseConnectAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_attachment


class CreateSseConnectAttachmentResponse(TypedDict, closed=True):
    sse_connect_attachment: NotRequired[
        "capo_networkmanager.types.sse_connect_attachment.SseConnectAttachment"
    ]
    """<p>Information about the SSE connect core network attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSseConnectAttachmentResponse) -> dict:
    out: dict = {}
    if "sse_connect_attachment" in value:
        import capo_networkmanager.types.sse_connect_attachment

        out["SseConnectAttachment"] = (
            capo_networkmanager.types.sse_connect_attachment.serialize_json(
                value["sse_connect_attachment"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateSseConnectAttachmentResponse:
    out: CreateSseConnectAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectAttachment") is not None:
        import capo_networkmanager.types.sse_connect_attachment

        out["sse_connect_attachment"] = (
            capo_networkmanager.types.sse_connect_attachment.deserialize_json(
                data["SseConnectAttachment"]
            )
        )
    return out
