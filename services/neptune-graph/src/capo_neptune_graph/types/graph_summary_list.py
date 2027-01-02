"""Generated from Smithy shape ``com.amazonaws.neptunegraph#GraphSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_summary

GraphSummaryList: TypeAlias = list[
    "capo_neptune_graph.types.graph_summary.GraphSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GraphSummaryList:
    import capo_neptune_graph.types.graph_summary

    out: GraphSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_neptune_graph.types.graph_summary._deserialize_json(item))
    return out
