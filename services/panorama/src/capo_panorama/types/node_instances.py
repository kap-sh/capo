"""Generated from Smithy shape ``com.amazonaws.panorama#NodeInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.node_instance

NodeInstances: TypeAlias = list["capo_panorama.types.node_instance.NodeInstance"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeInstances:
    import capo_panorama.types.node_instance

    out: NodeInstances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.node_instance._deserialize_json(item))
    return out
