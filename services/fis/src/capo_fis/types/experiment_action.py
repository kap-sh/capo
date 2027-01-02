"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.action_id
    import capo_fis.types.experiment_action_description
    import capo_fis.types.experiment_action_end_time
    import capo_fis.types.experiment_action_parameter_map
    import capo_fis.types.experiment_action_start_after_list
    import capo_fis.types.experiment_action_start_time
    import capo_fis.types.experiment_action_state
    import capo_fis.types.experiment_action_target_map


class ExperimentAction(TypedDict, closed=True):
    action_id: NotRequired["capo_fis.types.action_id.ActionId"]
    """<p>The ID of the action.</p>"""
    description: NotRequired[
        "capo_fis.types.experiment_action_description.ExperimentActionDescription"
    ]
    """<p>The description for the action.</p>"""
    parameters: NotRequired[
        "capo_fis.types.experiment_action_parameter_map.ExperimentActionParameterMap"
    ]
    """<p>The parameters for the action.</p>"""
    targets: NotRequired[
        "capo_fis.types.experiment_action_target_map.ExperimentActionTargetMap"
    ]
    """<p>The targets for the action.</p>"""
    start_after: NotRequired[
        "capo_fis.types.experiment_action_start_after_list.ExperimentActionStartAfterList"
    ]
    """<p>The name of the action that must be completed before this action starts.</p>"""
    state: NotRequired["capo_fis.types.experiment_action_state.ExperimentActionState"]
    """<p>The state of the action.</p>"""
    start_time: NotRequired[
        "capo_fis.types.experiment_action_start_time.ExperimentActionStartTime"
    ]
    """<p>The time that the action started.</p>"""
    end_time: NotRequired[
        "capo_fis.types.experiment_action_end_time.ExperimentActionEndTime"
    ]
    """<p>The time that the action ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentAction:
    out: ExperimentAction = {}  # type: ignore[typeddict-item]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("parameters") is not None:
        import capo_fis.types.experiment_action_parameter_map

        out["parameters"] = (
            capo_fis.types.experiment_action_parameter_map._deserialize_json(
                data["parameters"]
            )
        )
    if data.get("targets") is not None:
        import capo_fis.types.experiment_action_target_map

        out["targets"] = capo_fis.types.experiment_action_target_map._deserialize_json(
            data["targets"]
        )
    if data.get("startAfter") is not None:
        import capo_fis.types.experiment_action_start_after_list

        out["start_after"] = (
            capo_fis.types.experiment_action_start_after_list._deserialize_json(
                data["startAfter"]
            )
        )
    if data.get("state") is not None:
        import capo_fis.types.experiment_action_state

        out["state"] = capo_fis.types.experiment_action_state._deserialize_json(
            data["state"]
        )
    if data.get("startTime") is not None:
        import capo_fis.types.experiment_action_start_time

        out["start_time"] = (
            capo_fis.types.experiment_action_start_time._deserialize_json(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_fis.types.experiment_action_end_time

        out["end_time"] = capo_fis.types.experiment_action_end_time._deserialize_json(
            data["endTime"]
        )
    return out
