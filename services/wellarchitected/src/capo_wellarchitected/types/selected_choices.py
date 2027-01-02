"""Generated from Smithy shape ``com.amazonaws.wellarchitected#SelectedChoices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_id

SelectedChoices: TypeAlias = list["capo_wellarchitected.types.choice_id.ChoiceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: SelectedChoices) -> list:
    return list(value)


def _deserialize_json(data: list) -> SelectedChoices:
    return [item for item in data if item is not None]
