"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfEndpoint``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.endpoint

__listOfEndpoint: TypeAlias = list["capo_mediaconvert.types.endpoint.Endpoint"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEndpoint:
    import capo_mediaconvert.types.endpoint

    out: __listOfEndpoint = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.endpoint._deserialize_json(item))
    return out
