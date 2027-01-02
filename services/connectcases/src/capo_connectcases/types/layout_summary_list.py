"""Generated from Smithy shape ``com.amazonaws.connectcases#LayoutSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.layout_summary

LayoutSummaryList: TypeAlias = list[
    "capo_connectcases.types.layout_summary.LayoutSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LayoutSummaryList:
    import capo_connectcases.types.layout_summary

    out: LayoutSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.layout_summary._deserialize_json(item))
    return out
