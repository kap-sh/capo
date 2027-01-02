"""Generated from Smithy shape ``com.amazonaws.connect#FlowAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.flow_association_summary

FlowAssociationSummaryList: TypeAlias = list[
    "capo_connect.types.flow_association_summary.FlowAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowAssociationSummaryList:
    import capo_connect.types.flow_association_summary

    out: FlowAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.flow_association_summary._deserialize_json(item))
    return out
