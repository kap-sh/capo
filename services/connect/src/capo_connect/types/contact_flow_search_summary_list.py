"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow

ContactFlowSearchSummaryList: TypeAlias = list[
    "capo_connect.types.contact_flow.ContactFlow"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactFlowSearchSummaryList:
    import capo_connect.types.contact_flow

    out: ContactFlowSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.contact_flow._deserialize_json(item))
    return out
