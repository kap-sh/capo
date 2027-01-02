"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileQuestionUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.selected_profile_choice_ids


class ProfileQuestionUpdate(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    selected_choice_ids: NotRequired[
        "capo_wellarchitected.types.selected_profile_choice_ids.SelectedProfileChoiceIds"
    ]
    """<p>The selected choices.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProfileQuestionUpdate) -> dict:
    out: dict = {}
    if "question_id" in value:
        out["QuestionId"] = value["question_id"]
    if "selected_choice_ids" in value:
        import capo_wellarchitected.types.selected_profile_choice_ids

        out["SelectedChoiceIds"] = (
            capo_wellarchitected.types.selected_profile_choice_ids._serialize_json(
                value["selected_choice_ids"]
            )
        )
    return out
