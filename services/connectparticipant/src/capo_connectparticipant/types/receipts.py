"""Generated from Smithy shape ``com.amazonaws.connectparticipant#Receipts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectparticipant.types.receipt

Receipts: TypeAlias = list["capo_connectparticipant.types.receipt.Receipt"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Receipts:
    import capo_connectparticipant.types.receipt

    out: Receipts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectparticipant.types.receipt._deserialize_json(item))
    return out
