"""Generated from Smithy shape ``com.amazonaws.wickr#GuestUserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.guest_user

GuestUserList: TypeAlias = list["capo_wickr.types.guest_user.GuestUser"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuestUserList:
    import capo_wickr.types.guest_user

    out: GuestUserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.guest_user._deserialize_json(item))
    return out
