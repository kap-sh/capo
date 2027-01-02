"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfEntitlement``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.entitlement

__listOfEntitlement: TypeAlias = list["capo_mediaconnect.types.entitlement.Entitlement"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEntitlement:
    import capo_mediaconnect.types.entitlement

    out: __listOfEntitlement = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.entitlement._deserialize_json(item))
    return out
