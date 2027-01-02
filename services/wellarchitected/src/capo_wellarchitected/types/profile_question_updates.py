"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileQuestionUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_question_update

ProfileQuestionUpdates: TypeAlias = list[
    "capo_wellarchitected.types.profile_question_update.ProfileQuestionUpdate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileQuestionUpdates) -> list:
    import capo_wellarchitected.types.profile_question_update

    out: list = []
    for item in value:
        out.append(
            capo_wellarchitected.types.profile_question_update._serialize_json(item)
        )
    return out
