"""Generated from Smithy shape ``com.amazonaws.wisdom#Highlights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.highlight

Highlights: TypeAlias = list["capo_wisdom.types.highlight.Highlight"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Highlights:
    import capo_wisdom.types.highlight

    out: Highlights = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wisdom.types.highlight._deserialize_json(item))
    return out
