"""Generated from Smithy shape ``com.amazonaws.qapps#CardValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.card_value

CardValueList: TypeAlias = list["capo_qapps.types.card_value.CardValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: CardValueList) -> list:
    import capo_qapps.types.card_value

    out: list = []
    for item in value:
        out.append(capo_qapps.types.card_value._serialize_json(item))
    return out
