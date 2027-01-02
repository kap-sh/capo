"""Generated from Smithy shape ``com.amazonaws.networkmanager#EdgeSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.edge_set

EdgeSetList: TypeAlias = list["capo_networkmanager.types.edge_set.EdgeSet"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeSetList:
    import capo_networkmanager.types.edge_set

    out: EdgeSetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.edge_set._deserialize_json(item))
    return out
