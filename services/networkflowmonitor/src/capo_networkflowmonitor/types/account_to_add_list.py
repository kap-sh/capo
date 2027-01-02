"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#AccountToAddList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.account_to_add

AccountToAddList: TypeAlias = list[
    "capo_networkflowmonitor.types.account_to_add.AccountToAdd"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountToAddList:
    import capo_networkflowmonitor.types.account_to_add

    out: AccountToAddList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkflowmonitor.types.account_to_add._deserialize_json(item))
    return out
