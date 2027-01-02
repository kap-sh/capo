"""Generated from Smithy shape ``com.amazonaws.guardduty#Actors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.actor

Actors: TypeAlias = list["capo_guardduty.types.actor.Actor"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Actors:
    import capo_guardduty.types.actor

    out: Actors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.actor._deserialize_json(item))
    return out
