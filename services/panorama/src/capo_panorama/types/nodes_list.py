"""Generated from Smithy shape ``com.amazonaws.panorama#NodesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.node

NodesList: TypeAlias = list["capo_panorama.types.node.Node"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> NodesList:
    import capo_panorama.types.node

    out: NodesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.node.deserialize_json(item))
    return out
