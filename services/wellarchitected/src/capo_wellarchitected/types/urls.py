"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Urls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.choice_content

Urls: TypeAlias = list["capo_wellarchitected.types.choice_content.ChoiceContent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Urls:
    import capo_wellarchitected.types.choice_content

    out: Urls = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.choice_content._deserialize_json(item))
    return out
