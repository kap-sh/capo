"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.source_endpoint_message

SourceEndpointMessageList: TypeAlias = list[
    "capo_mediaconnect.types.source_endpoint_message.SourceEndpointMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SourceEndpointMessageList:
    import capo_mediaconnect.types.source_endpoint_message

    out: SourceEndpointMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.source_endpoint_message._deserialize_json(item)
        )
    return out
