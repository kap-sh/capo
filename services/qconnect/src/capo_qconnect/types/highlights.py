"""Generated from Smithy shape ``com.amazonaws.qconnect#Highlights``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.highlight

Highlights: TypeAlias = list["capo_qconnect.types.highlight.Highlight"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Highlights:
    import capo_qconnect.types.highlight

    out: Highlights = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.highlight.deserialize_json(item))
    return out
