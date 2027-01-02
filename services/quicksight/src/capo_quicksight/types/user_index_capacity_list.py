"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIndexCapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.user_index_capacity

UserIndexCapacityList: TypeAlias = list[
    "capo_quicksight.types.user_index_capacity.UserIndexCapacity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserIndexCapacityList:
    import capo_quicksight.types.user_index_capacity

    out: UserIndexCapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.user_index_capacity._deserialize_json(item))
    return out
