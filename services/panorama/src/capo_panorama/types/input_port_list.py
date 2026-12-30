"""Generated from Smithy shape ``com.amazonaws.panorama#InputPortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.node_input_port

InputPortList: TypeAlias = list["capo_panorama.types.node_input_port.NodeInputPort"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InputPortList:
    import capo_panorama.types.node_input_port

    out: InputPortList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.node_input_port.deserialize_json(item))
    return out
