"""Generated from Smithy shape ``com.amazonaws.qapps#CardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.card_input

CardList: TypeAlias = list["capo_qapps.types.card_input.CardInput"]


# --- restJson1 ser/de ---
def _serialize_json(value: CardList) -> list:
    import capo_qapps.types.card_input

    out: list = []
    for item in value:
        out.append(capo_qapps.types.card_input._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CardList:
    import capo_qapps.types.card_input

    out: CardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.card_input._deserialize_json(item))
    return out
