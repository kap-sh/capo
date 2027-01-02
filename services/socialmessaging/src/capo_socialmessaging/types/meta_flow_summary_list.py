"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaFlowSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_flow_summary

MetaFlowSummaryList: TypeAlias = list[
    "capo_socialmessaging.types.meta_flow_summary.MetaFlowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetaFlowSummaryList:
    import capo_socialmessaging.types.meta_flow_summary

    out: MetaFlowSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_socialmessaging.types.meta_flow_summary._deserialize_json(item))
    return out
