"""Generated from Smithy shape ``com.amazonaws.connect#QuickConnectSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.quick_connect_summary

QuickConnectSummaryList: TypeAlias = list[
    "capo_connect.types.quick_connect_summary.QuickConnectSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuickConnectSummaryList:
    import capo_connect.types.quick_connect_summary

    out: QuickConnectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.quick_connect_summary._deserialize_json(item))
    return out
