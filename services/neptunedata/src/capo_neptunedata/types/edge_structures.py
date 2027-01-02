"""Generated from Smithy shape ``com.amazonaws.neptunedata#EdgeStructures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.edge_structure

EdgeStructures: TypeAlias = list["capo_neptunedata.types.edge_structure.EdgeStructure"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeStructures:
    import capo_neptunedata.types.edge_structure

    out: EdgeStructures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.edge_structure._deserialize_json(item))
    return out
