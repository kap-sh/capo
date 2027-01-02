"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModuleAliasSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module_alias_summary

ContactFlowModuleAliasSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_module_alias_summary.ContactFlowModuleAliasSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowModuleAliasSummaryList:
    import capo_connect.types.contact_flow_module_alias_summary

    out: ContactFlowModuleAliasSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.contact_flow_module_alias_summary._deserialize_json(item)
        )
    return out
