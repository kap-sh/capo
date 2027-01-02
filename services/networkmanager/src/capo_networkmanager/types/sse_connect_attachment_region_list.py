"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectAttachmentRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_attachment_region

SseConnectAttachmentRegionList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_attachment_region.SseConnectAttachmentRegion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SseConnectAttachmentRegionList:
    import capo_networkmanager.types.sse_connect_attachment_region

    out: SseConnectAttachmentRegionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.sse_connect_attachment_region._deserialize_json(
                item
            )
        )
    return out
