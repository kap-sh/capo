"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#TokenBalanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.token_balance

TokenBalanceList: TypeAlias = list[
    "capo_managedblockchain_query.types.token_balance.TokenBalance"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TokenBalanceList:
    import capo_managedblockchain_query.types.token_balance

    out: TokenBalanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.token_balance._deserialize_json(item)
        )
    return out
