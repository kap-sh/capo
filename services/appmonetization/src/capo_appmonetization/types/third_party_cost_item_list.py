"""Generated from Smithy shape ``com.amazonaws.appmonetization#ThirdPartyCostItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.third_party_cost_item

ThirdPartyCostItemList: TypeAlias = list[
    "capo_appmonetization.types.third_party_cost_item.ThirdPartyCostItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThirdPartyCostItemList:
    import capo_appmonetization.types.third_party_cost_item

    out: ThirdPartyCostItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.third_party_cost_item._deserialize_json(item)
        )
    return out
