"""Generated from Smithy shape ``com.amazonaws.neptunegraph#EdgeStructures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.edge_structure

EdgeStructures: TypeAlias = list[
    "capo_neptune_graph.types.edge_structure.EdgeStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeStructures:
    import capo_neptune_graph.types.edge_structure

    out: EdgeStructures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptune_graph.types.edge_structure._deserialize_json(item))
    return out
