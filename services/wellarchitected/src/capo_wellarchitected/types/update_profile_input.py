"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.profile_description
    import capo_wellarchitected.types.profile_question_updates


class UpdateProfileInput(TypedDict, closed=True):
    profile_arn: "capo_wellarchitected.types.profile_arn.ProfileArn"
    """<p>The profile ARN.</p>"""
    profile_description: NotRequired[
        "capo_wellarchitected.types.profile_description.ProfileDescription"
    ]
    """<p>The profile description.</p>"""
    profile_questions: NotRequired[
        "capo_wellarchitected.types.profile_question_updates.ProfileQuestionUpdates"
    ]
    """<p>Profile questions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProfileInput) -> dict:
    out: dict = {}
    if "profile_description" in value:
        out["ProfileDescription"] = value["profile_description"]
    if "profile_questions" in value:
        import capo_wellarchitected.types.profile_question_updates

        out["ProfileQuestions"] = (
            capo_wellarchitected.types.profile_question_updates._serialize_json(
                value["profile_questions"]
            )
        )
    return out
