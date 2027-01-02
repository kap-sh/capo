"""Generated from Smithy shape ``com.amazonaws.guardduty#AdminAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.admin_account

AdminAccounts: TypeAlias = list["capo_guardduty.types.admin_account.AdminAccount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdminAccounts:
    import capo_guardduty.types.admin_account

    out: AdminAccounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.admin_account._deserialize_json(item))
    return out
