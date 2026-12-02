"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectAttachmentRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_attachment_region

SseConnectAttachmentRegionList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_attachment_region.SseConnectAttachmentRegion"
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectAttachmentRegionList) -> list:
    import capo_networkmanager.types.sse_connect_attachment_region

    out: list = []
    for item in value:
        out.append(
            capo_networkmanager.types.sse_connect_attachment_region.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> SseConnectAttachmentRegionList:
    import capo_networkmanager.types.sse_connect_attachment_region

    out: SseConnectAttachmentRegionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.sse_connect_attachment_region.deserialize_json(
                item
            )
        )
    return out
