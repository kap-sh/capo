"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfListedGateway``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_gateway

__listOfListedGateway: TypeAlias = list[
    "capo_mediaconnect.types.listed_gateway.ListedGateway"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListedGateway:
    import capo_mediaconnect.types.listed_gateway

    out: __listOfListedGateway = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_gateway._deserialize_json(item))
    return out
