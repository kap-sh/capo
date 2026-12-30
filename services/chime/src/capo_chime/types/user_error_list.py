"""Generated from Smithy shape ``com.amazonaws.chime#UserErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.user_error

UserErrorList: TypeAlias = list["capo_chime.types.user_error.UserError"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UserErrorList:
    import capo_chime.types.user_error

    out: UserErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.user_error.deserialize_json(item))
    return out
