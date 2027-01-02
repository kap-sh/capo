"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfListedEntitlement``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_entitlement

__listOfListedEntitlement: TypeAlias = list[
    "capo_mediaconnect.types.listed_entitlement.ListedEntitlement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfListedEntitlement:
    import capo_mediaconnect.types.listed_entitlement

    out: __listOfListedEntitlement = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.listed_entitlement._deserialize_json(item))
    return out
