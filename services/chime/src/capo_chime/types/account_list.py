"""Generated from Smithy shape ``com.amazonaws.chime#AccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.account

AccountList: TypeAlias = list["capo_chime.types.account.Account"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AccountList:
    import capo_chime.types.account

    out: AccountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.account.deserialize_json(item))
    return out
