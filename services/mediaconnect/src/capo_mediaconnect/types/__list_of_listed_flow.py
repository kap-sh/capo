"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfListedFlow``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_flow

__listOfListedFlow: TypeAlias = list["capo_mediaconnect.types.listed_flow.ListedFlow"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListedFlow:
    import capo_mediaconnect.types.listed_flow

    out: __listOfListedFlow = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_flow._deserialize_json(item))
    return out
