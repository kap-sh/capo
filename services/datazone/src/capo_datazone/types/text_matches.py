"""Generated from Smithy shape ``com.amazonaws.datazone#TextMatches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.text_match_item

TextMatches: TypeAlias = list["capo_datazone.types.text_match_item.TextMatchItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TextMatches:
    import capo_datazone.types.text_match_item

    out: TextMatches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.text_match_item._deserialize_json(item))
    return out
