"""Generated from Smithy shape ``com.amazonaws.appfabric#UserAccessTasksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appfabric.types.user_access_task_item

UserAccessTasksList: TypeAlias = list[
    "capo_appfabric.types.user_access_task_item.UserAccessTaskItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UserAccessTasksList:
    import capo_appfabric.types.user_access_task_item

    out: UserAccessTasksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appfabric.types.user_access_task_item.deserialize_json(item))
    return out
