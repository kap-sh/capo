"""Generated from Smithy shape ``com.amazonaws.panorama#OutputPortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.node_output_port

OutputPortList: TypeAlias = list["capo_panorama.types.node_output_port.NodeOutputPort"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OutputPortList:
    import capo_panorama.types.node_output_port

    out: OutputPortList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.node_output_port._deserialize_json(item))
    return out
