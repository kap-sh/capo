"""Generated from Smithy shape ``com.amazonaws.neptunedata#NodeStructures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptunedata.types.node_structure

NodeStructures: TypeAlias = list["capo_neptunedata.types.node_structure.NodeStructure"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> NodeStructures:
    import capo_neptunedata.types.node_structure

    out: NodeStructures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptunedata.types.node_structure.deserialize_json(item))
    return out
