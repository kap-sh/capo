"""Generated from Smithy shape ``com.amazonaws.wickr#GuestUserHistoryCountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.guest_user_history_count

GuestUserHistoryCountList: TypeAlias = list[
    "capo_wickr.types.guest_user_history_count.GuestUserHistoryCount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuestUserHistoryCountList:
    import capo_wickr.types.guest_user_history_count

    out: GuestUserHistoryCountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.guest_user_history_count._deserialize_json(item))
    return out
