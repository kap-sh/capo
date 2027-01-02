"""Generated from Smithy shape ``com.amazonaws.wellarchitected#PreferenceUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.preference_update

PreferenceUpdates: TypeAlias = list[
    "capo_wellarchitected.types.preference_update.PreferenceUpdate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PreferenceUpdates) -> list:
    import capo_wellarchitected.types.preference_update

    out: list = []
    for item in value:
        out.append(capo_wellarchitected.types.preference_update._serialize_json(item))
    return out
