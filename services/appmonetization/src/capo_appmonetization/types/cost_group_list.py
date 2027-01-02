"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.cost_group

CostGroupList: TypeAlias = list["capo_appmonetization.types.cost_group.CostGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CostGroupList:
    import capo_appmonetization.types.cost_group

    out: CostGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.cost_group._deserialize_json(item))
    return out
