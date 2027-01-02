"""Generated from Smithy shape ``com.amazonaws.databrew#SendProjectSessionActionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.client_session_id
    import capo_databrew.types.preview
    import capo_databrew.types.project_name
    import capo_databrew.types.recipe_step
    import capo_databrew.types.step_index
    import capo_databrew.types.view_frame


class SendProjectSessionActionRequest(TypedDict, closed=True):
    preview: NotRequired["capo_databrew.types.preview.Preview"]
    """<p>If true, the result of the recipe step will be returned, but not applied.</p>"""
    name: "capo_databrew.types.project_name.ProjectName"
    """<p>The name of the project to apply the action to.</p>"""
    recipe_step: NotRequired["capo_databrew.types.recipe_step.RecipeStep"]
    step_index: NotRequired["capo_databrew.types.step_index.StepIndex"]
    """<p>The index from which to preview a step. This index is used to preview the result of steps that have already been applied, so that the resulting view frame is from earlier in the view frame stack.</p>"""
    client_session_id: NotRequired[
        "capo_databrew.types.client_session_id.ClientSessionId"
    ]
    """<p>A unique identifier for an interactive session that's currently open and ready for work. The action will be performed on this session.</p>"""
    view_frame: NotRequired["capo_databrew.types.view_frame.ViewFrame"]


# --- restJson1 ser/de ---
def _serialize_json(value: SendProjectSessionActionRequest) -> dict:
    out: dict = {}
    if "preview" in value:
        out["Preview"] = value["preview"]
    if "recipe_step" in value:
        import capo_databrew.types.recipe_step

        out["RecipeStep"] = capo_databrew.types.recipe_step._serialize_json(
            value["recipe_step"]
        )
    if "step_index" in value:
        out["StepIndex"] = value["step_index"]
    if "client_session_id" in value:
        out["ClientSessionId"] = value["client_session_id"]
    if "view_frame" in value:
        import capo_databrew.types.view_frame

        out["ViewFrame"] = capo_databrew.types.view_frame._serialize_json(
            value["view_frame"]
        )
    return out


def _redact_sensitive(value: SendProjectSessionActionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_session_id" in value:
        out["client_session_id"] = "*** Sensitive Data Redacted ***"
    return out
