"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#BatchGetTokenBalanceErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.batch_get_token_balance_error_item

BatchGetTokenBalanceErrors: TypeAlias = list[
    "capo_managedblockchain_query.types.batch_get_token_balance_error_item.BatchGetTokenBalanceErrorItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetTokenBalanceErrors:
    import capo_managedblockchain_query.types.batch_get_token_balance_error_item

    out: BatchGetTokenBalanceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.batch_get_token_balance_error_item._deserialize_json(
                item
            )
        )
    return out
