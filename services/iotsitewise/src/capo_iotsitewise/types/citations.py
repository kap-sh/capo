"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Citations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.citation

Citations: TypeAlias = list["capo_iotsitewise.types.citation.Citation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Citations:
    import capo_iotsitewise.types.citation

    out: Citations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.citation._deserialize_json(item))
    return out
