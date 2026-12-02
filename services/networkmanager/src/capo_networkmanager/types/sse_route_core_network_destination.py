"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRouteCoreNetworkDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment_id


class SseRouteCoreNetworkDestination(TypedDict, closed=True):
    sse_connect_core_network_attachment_id: NotRequired[
        "capo_networkmanager.types.attachment_id.AttachmentId"
    ]
    """<p>The ID of the SSE connect core network attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseRouteCoreNetworkDestination) -> dict:
    out: dict = {}
    if "sse_connect_core_network_attachment_id" in value:
        out["SseConnectCoreNetworkAttachmentId"] = value[
            "sse_connect_core_network_attachment_id"
        ]
    return out


def deserialize_json(data: dict) -> SseRouteCoreNetworkDestination:
    out: SseRouteCoreNetworkDestination = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectCoreNetworkAttachmentId") is not None:
        out["sse_connect_core_network_attachment_id"] = data[
            "SseConnectCoreNetworkAttachmentId"
        ]
    return out
