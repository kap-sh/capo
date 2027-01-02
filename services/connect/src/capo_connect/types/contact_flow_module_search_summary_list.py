"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModuleSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module

ContactFlowModuleSearchSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_module.ContactFlowModule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowModuleSearchSummaryList:
    import capo_connect.types.contact_flow_module

    out: ContactFlowModuleSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.contact_flow_module._deserialize_json(item))
    return out
