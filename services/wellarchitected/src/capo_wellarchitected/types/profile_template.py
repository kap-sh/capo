"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.profile_name
    import capo_wellarchitected.types.template_questions


class ProfileTemplate(TypedDict, closed=True):
    template_name: NotRequired["capo_wellarchitected.types.profile_name.ProfileName"]
    """<p>The name of the profile template.</p>"""
    template_questions: NotRequired[
        "capo_wellarchitected.types.template_questions.TemplateQuestions"
    ]
    """<p>Profile template questions.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the profile template was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the profile template was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileTemplate:
    out: ProfileTemplate = {}  # type: ignore[typeddict-item]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("TemplateQuestions") is not None:
        import capo_wellarchitected.types.template_questions

        out["template_questions"] = (
            capo_wellarchitected.types.template_questions._deserialize_json(
                data["TemplateQuestions"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["created_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
