"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#TransactionOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.transaction_output_item

TransactionOutputList: TypeAlias = list[
    "capo_managedblockchain_query.types.transaction_output_item.TransactionOutputItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TransactionOutputList:
    import capo_managedblockchain_query.types.transaction_output_item

    out: TransactionOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.transaction_output_item._deserialize_json(
                item
            )
        )
    return out
