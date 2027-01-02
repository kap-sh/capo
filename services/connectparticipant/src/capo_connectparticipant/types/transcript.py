"""Generated from Smithy shape ``com.amazonaws.connectparticipant#Transcript``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectparticipant.types.item

Transcript: TypeAlias = list["capo_connectparticipant.types.item.Item"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Transcript:
    import capo_connectparticipant.types.item

    out: Transcript = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectparticipant.types.item._deserialize_json(item))
    return out
