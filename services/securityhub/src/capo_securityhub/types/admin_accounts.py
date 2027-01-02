"""Generated from Smithy shape ``com.amazonaws.securityhub#AdminAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.admin_account

AdminAccounts: TypeAlias = list["capo_securityhub.types.admin_account.AdminAccount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdminAccounts:
    import capo_securityhub.types.admin_account

    out: AdminAccounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.admin_account._deserialize_json(item))
    return out
