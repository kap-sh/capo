"""Generated from Smithy shape ``com.amazonaws.inspector2#DelegatedAdminAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.delegated_admin_account

DelegatedAdminAccountList: TypeAlias = list[
    "capo_inspector2.types.delegated_admin_account.DelegatedAdminAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DelegatedAdminAccountList:
    import capo_inspector2.types.delegated_admin_account

    out: DelegatedAdminAccountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.delegated_admin_account._deserialize_json(item)
        )
    return out
