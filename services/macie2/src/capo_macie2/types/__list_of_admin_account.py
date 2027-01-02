"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfAdminAccount``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.admin_account

__listOfAdminAccount: TypeAlias = list["capo_macie2.types.admin_account.AdminAccount"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfAdminAccount:
    import capo_macie2.types.admin_account

    out: __listOfAdminAccount = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.admin_account._deserialize_json(item))
    return out
