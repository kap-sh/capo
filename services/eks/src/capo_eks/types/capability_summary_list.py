"""Generated from Smithy shape ``com.amazonaws.eks#CapabilitySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.capability_summary

CapabilitySummaryList: TypeAlias = list[
    "capo_eks.types.capability_summary.CapabilitySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CapabilitySummaryList:
    import capo_eks.types.capability_summary

    out: CapabilitySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.capability_summary._deserialize_json(item))
    return out
