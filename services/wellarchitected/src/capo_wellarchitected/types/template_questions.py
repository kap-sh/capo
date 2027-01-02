"""Generated from Smithy shape ``com.amazonaws.wellarchitected#TemplateQuestions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_template_question

TemplateQuestions: TypeAlias = list[
    "capo_wellarchitected.types.profile_template_question.ProfileTemplateQuestion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateQuestions:
    import capo_wellarchitected.types.profile_template_question

    out: TemplateQuestions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.profile_template_question._deserialize_json(item)
        )
    return out
