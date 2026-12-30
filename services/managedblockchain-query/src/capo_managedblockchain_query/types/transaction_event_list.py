"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#TransactionEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain_query.types.transaction_event

TransactionEventList: TypeAlias = list[
    "capo_managedblockchain_query.types.transaction_event.TransactionEvent"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TransactionEventList:
    import capo_managedblockchain_query.types.transaction_event

    out: TransactionEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_managedblockchain_query.types.transaction_event.deserialize_json(item)
        )
    return out
