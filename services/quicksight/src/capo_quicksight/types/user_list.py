"""Generated from Smithy shape ``com.amazonaws.quicksight#UserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.user

UserList: TypeAlias = list["capo_quicksight.types.user.User"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UserList:
    import capo_quicksight.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.user.deserialize_json(item))
    return out
