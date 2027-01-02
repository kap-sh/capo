"""Generated from Smithy shape ``com.amazonaws.detective#UnprocessedGraphList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.unprocessed_graph

UnprocessedGraphList: TypeAlias = list[
    "capo_detective.types.unprocessed_graph.UnprocessedGraph"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedGraphList:
    import capo_detective.types.unprocessed_graph

    out: UnprocessedGraphList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.unprocessed_graph._deserialize_json(item))
    return out
