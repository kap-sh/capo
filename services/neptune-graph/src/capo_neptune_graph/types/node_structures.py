"""Generated from Smithy shape ``com.amazonaws.neptunegraph#NodeStructures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.node_structure

NodeStructures: TypeAlias = list[
    "capo_neptune_graph.types.node_structure.NodeStructure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeStructures:
    import capo_neptune_graph.types.node_structure

    out: NodeStructures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptune_graph.types.node_structure._deserialize_json(item))
    return out
