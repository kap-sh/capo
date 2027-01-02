"""Generated from Smithy shape ``com.amazonaws.sso#AccountListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso.types.account_info

AccountListType: TypeAlias = list["capo_sso.types.account_info.AccountInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountListType:
    import capo_sso.types.account_info

    out: AccountListType = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso.types.account_info._deserialize_json(item))
    return out
