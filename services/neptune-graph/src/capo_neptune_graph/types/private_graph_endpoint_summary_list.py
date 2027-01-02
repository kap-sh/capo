"""Generated from Smithy shape ``com.amazonaws.neptunegraph#PrivateGraphEndpointSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_neptune_graph.types.private_graph_endpoint_summary

PrivateGraphEndpointSummaryList: TypeAlias = list[
    "capo_neptune_graph.types.private_graph_endpoint_summary.PrivateGraphEndpointSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivateGraphEndpointSummaryList:
    import capo_neptune_graph.types.private_graph_endpoint_summary

    out: PrivateGraphEndpointSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_neptune_graph.types.private_graph_endpoint_summary._deserialize_json(
                item
            )
        )
    return out
