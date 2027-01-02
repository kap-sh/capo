"""Generated from Smithy shape ``com.amazonaws.notifications#MemberAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.member_account

MemberAccounts: TypeAlias = list[
    "capo_notifications.types.member_account.MemberAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberAccounts:
    import capo_notifications.types.member_account

    out: MemberAccounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_notifications.types.member_account._deserialize_json(item))
    return out
