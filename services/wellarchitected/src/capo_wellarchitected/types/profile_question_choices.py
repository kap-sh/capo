"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileQuestionChoices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_choice

ProfileQuestionChoices: TypeAlias = list[
    "capo_wellarchitected.types.profile_choice.ProfileChoice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileQuestionChoices:
    import capo_wellarchitected.types.profile_choice

    out: ProfileQuestionChoices = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.profile_choice._deserialize_json(item))
    return out
