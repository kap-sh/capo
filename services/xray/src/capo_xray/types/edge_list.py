"""Generated from Smithy shape ``com.amazonaws.xray#EdgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.edge

EdgeList: TypeAlias = list["capo_xray.types.edge.Edge"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeList:
    import capo_xray.types.edge

    out: EdgeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.edge._deserialize_json(item))
    return out
