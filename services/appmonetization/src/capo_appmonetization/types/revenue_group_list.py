"""Generated from Smithy shape ``com.amazonaws.appmonetization#RevenueGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.revenue_group

RevenueGroupList: TypeAlias = list[
    "capo_appmonetization.types.revenue_group.RevenueGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RevenueGroupList:
    import capo_appmonetization.types.revenue_group

    out: RevenueGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.revenue_group._deserialize_json(item))
    return out
