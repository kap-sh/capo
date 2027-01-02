"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModulesSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module_summary

ContactFlowModulesSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_module_summary.ContactFlowModuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowModulesSummaryList:
    import capo_connect.types.contact_flow_module_summary

    out: ContactFlowModulesSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.contact_flow_module_summary._deserialize_json(item)
        )
    return out
