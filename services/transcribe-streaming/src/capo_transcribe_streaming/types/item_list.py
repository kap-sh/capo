"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#ItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.item

ItemList: TypeAlias = list["capo_transcribe_streaming.types.item.Item"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ItemList:
    import capo_transcribe_streaming.types.item

    out: ItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe_streaming.types.item._deserialize_json(item))
    return out
