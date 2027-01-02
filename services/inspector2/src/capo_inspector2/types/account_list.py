"""Generated from Smithy shape ``com.amazonaws.inspector2#AccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.account

AccountList: TypeAlias = list["capo_inspector2.types.account.Account"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountList:
    import capo_inspector2.types.account

    out: AccountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.account._deserialize_json(item))
    return out
