"""Generated from Smithy shape ``com.amazonaws.drs#Accounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.account

Accounts: TypeAlias = list["capo_drs.types.account.Account"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Accounts:
    import capo_drs.types.account

    out: Accounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.account.deserialize_json(item))
    return out
