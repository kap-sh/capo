"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#GetTokenBalanceInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.batch_get_token_balance_input_item

GetTokenBalanceInputList: TypeAlias = list[
    "capo_managedblockchain_query.types.batch_get_token_balance_input_item.BatchGetTokenBalanceInputItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GetTokenBalanceInputList) -> list:
    import capo_managedblockchain_query.types.batch_get_token_balance_input_item

    out: list = []
    for item in value:
        out.append(
            capo_managedblockchain_query.types.batch_get_token_balance_input_item._serialize_json(
                item
            )
        )
    return out
