"""Generated from Smithy shape ``com.amazonaws.connect#QuickConnectSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.quick_connect

QuickConnectSearchSummaryList: TypeAlias = list[
    "capo_connect.types.quick_connect.QuickConnect"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QuickConnectSearchSummaryList:
    import capo_connect.types.quick_connect

    out: QuickConnectSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.quick_connect._deserialize_json(item))
    return out
