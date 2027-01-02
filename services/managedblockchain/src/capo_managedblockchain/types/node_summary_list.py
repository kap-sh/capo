"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NodeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.node_summary

NodeSummaryList: TypeAlias = list[
    "capo_managedblockchain.types.node_summary.NodeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeSummaryList:
    import capo_managedblockchain.types.node_summary

    out: NodeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.node_summary._deserialize_json(item))
    return out
