"""Generated from Smithy shape ``com.amazonaws.datazone#LineageNodeReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.lineage_node_reference

LineageNodeReferenceList: TypeAlias = list[
    "capo_datazone.types.lineage_node_reference.LineageNodeReference"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LineageNodeReferenceList:
    import capo_datazone.types.lineage_node_reference

    out: LineageNodeReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.lineage_node_reference._deserialize_json(item))
    return out
