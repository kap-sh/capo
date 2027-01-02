"""Generated from Smithy shape ``com.amazonaws.qapps#UserAppsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.user_app_item

UserAppsList: TypeAlias = list["capo_qapps.types.user_app_item.UserAppItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserAppsList:
    import capo_qapps.types.user_app_item

    out: UserAppsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.user_app_item._deserialize_json(item))
    return out
