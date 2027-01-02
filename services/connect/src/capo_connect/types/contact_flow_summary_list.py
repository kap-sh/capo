"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_summary

ContactFlowSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow_summary.ContactFlowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowSummaryList:
    import capo_connect.types.contact_flow_summary

    out: ContactFlowSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.contact_flow_summary._deserialize_json(item))
    return out
