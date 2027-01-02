"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Choices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice

Choices: TypeAlias = list["capo_wellarchitected.types.choice.Choice"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Choices:
    import capo_wellarchitected.types.choice

    out: Choices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.choice._deserialize_json(item))
    return out
