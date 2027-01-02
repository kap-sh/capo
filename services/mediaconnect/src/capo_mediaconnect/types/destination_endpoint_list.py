"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DestinationEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_endpoint

DestinationEndpointList: TypeAlias = list[
    "capo_mediaconnect.types.destination_endpoint.DestinationEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DestinationEndpointList:
    import capo_mediaconnect.types.destination_endpoint

    out: DestinationEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.destination_endpoint._deserialize_json(item))
    return out
