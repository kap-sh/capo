"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfMessageDetail``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.message_detail

__listOfMessageDetail: TypeAlias = list[
    "capo_mediaconnect.types.message_detail.MessageDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMessageDetail:
    import capo_mediaconnect.types.message_detail

    out: __listOfMessageDetail = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.message_detail._deserialize_json(item))
    return out
