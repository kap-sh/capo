"""Generated from Smithy shape ``com.amazonaws.appflow#FlowList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.flow_definition

FlowList: TypeAlias = list["capo_appflow.types.flow_definition.FlowDefinition"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowList:
    import capo_appflow.types.flow_definition

    out: FlowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.flow_definition._deserialize_json(item))
    return out
