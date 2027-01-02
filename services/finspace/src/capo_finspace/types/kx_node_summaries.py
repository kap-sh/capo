"""Generated from Smithy shape ``com.amazonaws.finspace#KxNodeSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_node

KxNodeSummaries: TypeAlias = list["capo_finspace.types.kx_node.KxNode"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxNodeSummaries:
    import capo_finspace.types.kx_node

    out: KxNodeSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_node._deserialize_json(item))
    return out
