"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_version_summary

ContactFlowVersionSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_version_summary.ContactFlowVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowVersionSummaryList:
    import capo_connect.types.contact_flow_version_summary

    out: ContactFlowVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.contact_flow_version_summary._deserialize_json(item)
        )
    return out
