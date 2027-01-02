"""Generated from Smithy shape ``com.amazonaws.qapps#CardStatusMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.card_status
    import capo_qapps.types.uuid

CardStatusMap: TypeAlias = dict[
    "capo_qapps.types.uuid.UUID", "capo_qapps.types.card_status.CardStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CardStatusMap:
    out: CardStatusMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_qapps.types.card_status

        out[key] = capo_qapps.types.card_status._deserialize_json(value)
    return out
