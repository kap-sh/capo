"""Generated from Smithy shape ``com.amazonaws.inspector2#AccountStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.account_state

AccountStateList: TypeAlias = list["capo_inspector2.types.account_state.AccountState"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountStateList:
    import capo_inspector2.types.account_state

    out: AccountStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.account_state._deserialize_json(item))
    return out
