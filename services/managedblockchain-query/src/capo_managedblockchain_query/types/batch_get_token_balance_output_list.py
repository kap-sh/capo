"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#BatchGetTokenBalanceOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.batch_get_token_balance_output_item

BatchGetTokenBalanceOutputList: TypeAlias = list[
    "capo_managedblockchain_query.types.batch_get_token_balance_output_item.BatchGetTokenBalanceOutputItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetTokenBalanceOutputList:
    import capo_managedblockchain_query.types.batch_get_token_balance_output_item

    out: BatchGetTokenBalanceOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.batch_get_token_balance_output_item._deserialize_json(
                item
            )
        )
    return out
