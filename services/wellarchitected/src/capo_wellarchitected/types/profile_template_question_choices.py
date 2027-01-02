"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileTemplateQuestionChoices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_template_choice

ProfileTemplateQuestionChoices: TypeAlias = list[
    "capo_wellarchitected.types.profile_template_choice.ProfileTemplateChoice"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileTemplateQuestionChoices:
    import capo_wellarchitected.types.profile_template_choice

    out: ProfileTemplateQuestionChoices = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.profile_template_choice._deserialize_json(item)
        )
    return out
