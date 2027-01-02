"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModuleVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module_version_summary

ContactFlowModuleVersionSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_module_version_summary.ContactFlowModuleVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowModuleVersionSummaryList:
    import capo_connect.types.contact_flow_module_version_summary

    out: ContactFlowModuleVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.contact_flow_module_version_summary._deserialize_json(
                item
            )
        )
    return out
