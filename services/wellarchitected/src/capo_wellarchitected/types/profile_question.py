"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileQuestion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.max_selected_profile_choices
    import capo_wellarchitected.types.min_selected_profile_choices
    import capo_wellarchitected.types.profile_question_choices
    import capo_wellarchitected.types.question_description
    import capo_wellarchitected.types.question_id
    import capo_wellarchitected.types.question_title
    import capo_wellarchitected.types.selected_choice_ids


class ProfileQuestion(TypedDict, closed=True):
    question_id: NotRequired["capo_wellarchitected.types.question_id.QuestionId"]
    question_title: NotRequired[
        "capo_wellarchitected.types.question_title.QuestionTitle"
    ]
    question_description: NotRequired[
        "capo_wellarchitected.types.question_description.QuestionDescription"
    ]
    question_choices: NotRequired[
        "capo_wellarchitected.types.profile_question_choices.ProfileQuestionChoices"
    ]
    """<p>The question choices.</p>"""
    selected_choice_ids: NotRequired[
        "capo_wellarchitected.types.selected_choice_ids.SelectedChoiceIds"
    ]
    """<p>The selected choices.</p>"""
    min_selected_choices: NotRequired[
        "capo_wellarchitected.types.min_selected_profile_choices.MinSelectedProfileChoices"
    ]
    """<p>The minimum number of selected choices.</p>"""
    max_selected_choices: NotRequired[
        "capo_wellarchitected.types.max_selected_profile_choices.MaxSelectedProfileChoices"
    ]
    """<p>The maximum number of selected choices.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileQuestion:
    out: ProfileQuestion = {}  # type: ignore[typeddict-item]
    if data.get("QuestionId") is not None:
        out["question_id"] = data["QuestionId"]
    if data.get("QuestionTitle") is not None:
        out["question_title"] = data["QuestionTitle"]
    if data.get("QuestionDescription") is not None:
        out["question_description"] = data["QuestionDescription"]
    if data.get("QuestionChoices") is not None:
        import capo_wellarchitected.types.profile_question_choices

        out["question_choices"] = (
            capo_wellarchitected.types.profile_question_choices._deserialize_json(
                data["QuestionChoices"]
            )
        )
    if data.get("SelectedChoiceIds") is not None:
        import capo_wellarchitected.types.selected_choice_ids

        out["selected_choice_ids"] = (
            capo_wellarchitected.types.selected_choice_ids._deserialize_json(
                data["SelectedChoiceIds"]
            )
        )
    if data.get("MinSelectedChoices") is not None:
        out["min_selected_choices"] = data["MinSelectedChoices"]
    if data.get("MaxSelectedChoices") is not None:
        out["max_selected_choices"] = data["MaxSelectedChoices"]
    return out
