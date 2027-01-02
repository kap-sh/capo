"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#Matches``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.match

Matches: TypeAlias = list["capo_codeguruprofiler.types.match.Match"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Matches:
    import capo_codeguruprofiler.types.match

    out: Matches = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguruprofiler.types.match._deserialize_json(item))
    return out
