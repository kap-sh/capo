"""Generated from Smithy shape ``com.amazonaws.connect#AllowedFlowModules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.flow_module

AllowedFlowModules: TypeAlias = list["capo_connect.types.flow_module.FlowModule"]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedFlowModules) -> list:
    import capo_connect.types.flow_module

    out: list = []
    for item in value:
        out.append(capo_connect.types.flow_module._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AllowedFlowModules:
    import capo_connect.types.flow_module

    out: AllowedFlowModules = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.flow_module._deserialize_json(item))
    return out
