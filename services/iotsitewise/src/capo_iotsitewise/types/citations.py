"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Citations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.citation

Citations: TypeAlias = list["capo_iotsitewise.types.citation.Citation"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Citations:
    import capo_iotsitewise.types.citation

    out: Citations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.citation.deserialize_json(item))
    return out
