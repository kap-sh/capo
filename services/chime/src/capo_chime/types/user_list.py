"""Generated from Smithy shape ``com.amazonaws.chime#UserList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.user

UserList: TypeAlias = list["capo_chime.types.user.User"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserList:
    import capo_chime.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.user._deserialize_json(item))
    return out


def _redact_sensitive(value: UserList) -> list[Any]:
    import capo_chime.types.user

    return [capo_chime.types.user._redact_sensitive(item) for item in value]
