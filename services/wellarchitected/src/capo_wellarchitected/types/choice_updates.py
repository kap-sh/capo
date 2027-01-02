"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ChoiceUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_id
    import capo_wellarchitected.types.choice_update

ChoiceUpdates: TypeAlias = dict[
    "capo_wellarchitected.types.choice_id.ChoiceId",
    "capo_wellarchitected.types.choice_update.ChoiceUpdate",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ChoiceUpdates) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_wellarchitected.types.choice_update

        out[key] = capo_wellarchitected.types.choice_update._serialize_json(value)
    return out
