"""Generated from Smithy shape ``com.amazonaws.wickr#BlockedGuestUserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.blocked_guest_user

BlockedGuestUserList: TypeAlias = list[
    "capo_wickr.types.blocked_guest_user.BlockedGuestUser"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BlockedGuestUserList:
    import capo_wickr.types.blocked_guest_user

    out: BlockedGuestUserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.blocked_guest_user._deserialize_json(item))
    return out
