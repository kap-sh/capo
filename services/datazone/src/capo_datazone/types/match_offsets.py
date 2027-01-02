"""Generated from Smithy shape ``com.amazonaws.datazone#MatchOffsets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.match_offset

MatchOffsets: TypeAlias = list["capo_datazone.types.match_offset.MatchOffset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchOffsets:
    import capo_datazone.types.match_offset

    out: MatchOffsets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.match_offset._deserialize_json(item))
    return out
