"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FlowModuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_module

FlowModuleList: TypeAlias = list["capo_rtbfabric.types.flow_module.FlowModule"]


# --- restJson1 ser/de ---
def _serialize_json(value: FlowModuleList) -> list:
    import capo_rtbfabric.types.flow_module

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.flow_module._serialize_json(item))
    return out


def _deserialize_json(data: list) -> FlowModuleList:
    import capo_rtbfabric.types.flow_module

    out: FlowModuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.flow_module._deserialize_json(item))
    return out
