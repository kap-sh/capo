"""Generated from Smithy shape ``com.amazonaws.datazone#LineageNodeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.lineage_node_summary

LineageNodeSummaries: TypeAlias = list[
    "capo_datazone.types.lineage_node_summary.LineageNodeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LineageNodeSummaries:
    import capo_datazone.types.lineage_node_summary

    out: LineageNodeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.lineage_node_summary._deserialize_json(item))
    return out
