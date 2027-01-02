"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UserTurnSlotOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.user_turn_slot_output

UserTurnSlotOutputList: TypeAlias = list[
    "capo_lex_models_v2.types.user_turn_slot_output.UserTurnSlotOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserTurnSlotOutputList:
    import capo_lex_models_v2.types.user_turn_slot_output

    out: UserTurnSlotOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.user_turn_slot_output._deserialize_json(item)
        )
    return out
