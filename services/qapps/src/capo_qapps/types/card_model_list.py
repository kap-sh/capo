"""Generated from Smithy shape ``com.amazonaws.qapps#CardModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.card

CardModelList: TypeAlias = list["capo_qapps.types.card.Card"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CardModelList:
    import capo_qapps.types.card

    out: CardModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.card._deserialize_json(item))
    return out
