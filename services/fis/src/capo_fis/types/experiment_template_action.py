"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.action_id
    import capo_fis.types.experiment_template_action_description
    import capo_fis.types.experiment_template_action_parameter_map
    import capo_fis.types.experiment_template_action_start_after_list
    import capo_fis.types.experiment_template_action_target_map


class ExperimentTemplateAction(TypedDict, closed=True):
    action_id: NotRequired["capo_fis.types.action_id.ActionId"]
    """<p>The ID of the action.</p>"""
    description: NotRequired[
        "capo_fis.types.experiment_template_action_description.ExperimentTemplateActionDescription"
    ]
    """<p>A description for the action.</p>"""
    parameters: NotRequired[
        "capo_fis.types.experiment_template_action_parameter_map.ExperimentTemplateActionParameterMap"
    ]
    """<p>The parameters for the action.</p>"""
    targets: NotRequired[
        "capo_fis.types.experiment_template_action_target_map.ExperimentTemplateActionTargetMap"
    ]
    """<p>The targets for the action.</p>"""
    start_after: NotRequired[
        "capo_fis.types.experiment_template_action_start_after_list.ExperimentTemplateActionStartAfterList"
    ]
    """<p>The name of the action that must be completed before the current action starts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateAction:
    out: ExperimentTemplateAction = {}  # type: ignore[typeddict-item]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parameters") is not None:
        import capo_fis.types.experiment_template_action_parameter_map

        out["parameters"] = (
            capo_fis.types.experiment_template_action_parameter_map._deserialize_json(
                data["parameters"]
            )
        )
    if data.get("targets") is not None:
        import capo_fis.types.experiment_template_action_target_map

        out["targets"] = (
            capo_fis.types.experiment_template_action_target_map._deserialize_json(
                data["targets"]
            )
        )
    if data.get("startAfter") is not None:
        import capo_fis.types.experiment_template_action_start_after_list

        out["start_after"] = (
            capo_fis.types.experiment_template_action_start_after_list._deserialize_json(
                data["startAfter"]
            )
        )
    return out
