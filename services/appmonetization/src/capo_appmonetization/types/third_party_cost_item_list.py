"""Generated from Smithy shape ``com.amazonaws.appmonetization#ThirdPartyCostItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.third_party_cost_item

ThirdPartyCostItemList: TypeAlias = list[
    "capo_appmonetization.types.third_party_cost_item.ThirdPartyCostItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: ThirdPartyCostItemList) -> list:
    import capo_appmonetization.types.third_party_cost_item

    out: list = []
    for item in value:
        out.append(
            capo_appmonetization.types.third_party_cost_item.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ThirdPartyCostItemList:
    import capo_appmonetization.types.third_party_cost_item

    out: ThirdPartyCostItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.third_party_cost_item.deserialize_json(item)
        )
    return out
