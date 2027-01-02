"""Generated from Smithy shape ``com.amazonaws.mediapackage#__listOfOriginEndpoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage.types.origin_endpoint

__listOfOriginEndpoint: TypeAlias = list[
    "capo_mediapackage.types.origin_endpoint.OriginEndpoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfOriginEndpoint:
    import capo_mediapackage.types.origin_endpoint

    out: __listOfOriginEndpoint = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage.types.origin_endpoint._deserialize_json(item))
    return out
