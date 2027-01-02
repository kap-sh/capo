"""Generated from Smithy shape ``com.amazonaws.mgn#ManagedAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.managed_account

ManagedAccounts: TypeAlias = list["capo_mgn.types.managed_account.ManagedAccount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ManagedAccounts:
    import capo_mgn.types.managed_account

    out: ManagedAccounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.managed_account._deserialize_json(item))
    return out
