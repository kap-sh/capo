"""Generated from Smithy shape ``com.amazonaws.mediaconnect#SourceEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.source_endpoint

SourceEndpointList: TypeAlias = list[
    "capo_mediaconnect.types.source_endpoint.SourceEndpoint"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SourceEndpointList:
    import capo_mediaconnect.types.source_endpoint

    out: SourceEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.source_endpoint.deserialize_json(item))
    return out
