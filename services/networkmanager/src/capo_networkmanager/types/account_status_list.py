"""Generated from Smithy shape ``com.amazonaws.networkmanager#AccountStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.account_status

AccountStatusList: TypeAlias = list[
    "capo_networkmanager.types.account_status.AccountStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountStatusList:
    import capo_networkmanager.types.account_status

    out: AccountStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.account_status._deserialize_json(item))
    return out
