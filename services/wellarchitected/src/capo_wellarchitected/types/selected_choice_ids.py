"""Generated from Smithy shape ``com.amazonaws.wellarchitected#SelectedChoiceIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_id

SelectedChoiceIds: TypeAlias = list["capo_wellarchitected.types.choice_id.ChoiceId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SelectedChoiceIds:
    return [item for item in data if item is not None]
