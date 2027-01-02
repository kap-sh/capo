"""Generated from Smithy shape ``com.amazonaws.mpa#UpdateActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.update_action

UpdateActions: TypeAlias = list["capo_mpa.types.update_action.UpdateAction"]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateActions) -> list:
    import capo_mpa.types.update_action

    out: list = []
    for item in value:
        out.append(capo_mpa.types.update_action._serialize_json(item))
    return out
