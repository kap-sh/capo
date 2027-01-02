"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedDestinationEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_destination_endpoint

ListedDestinationEndpointList: TypeAlias = list[
    "capo_mediaconnect.types.listed_destination_endpoint.ListedDestinationEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListedDestinationEndpointList:
    import capo_mediaconnect.types.listed_destination_endpoint

    out: ListedDestinationEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.listed_destination_endpoint._deserialize_json(item)
        )
    return out
