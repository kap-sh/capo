"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#GetTemplateStepResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.step_action_type
    import capo_migrationhuborchestrator.types.step_automation_configuration
    import capo_migrationhuborchestrator.types.step_group_id
    import capo_migrationhuborchestrator.types.step_id
    import capo_migrationhuborchestrator.types.step_output_list
    import capo_migrationhuborchestrator.types.string_list
    import capo_migrationhuborchestrator.types.template_id


class GetTemplateStepResponse(TypedDict, closed=True):
    id: NotRequired["capo_migrationhuborchestrator.types.step_id.StepId"]
    """<p>The ID of the step.</p>"""
    step_group_id: NotRequired[
        "capo_migrationhuborchestrator.types.step_group_id.StepGroupId"
    ]
    """<p>The ID of the step group.</p>"""
    template_id: NotRequired[
        "capo_migrationhuborchestrator.types.template_id.TemplateId"
    ]
    """<p>The ID of the template.</p>"""
    name: NotRequired["str"]
    """<p>The name of the step.</p>"""
    description: NotRequired["str"]
    """<p>The description of the step.</p>"""
    step_action_type: NotRequired[
        "capo_migrationhuborchestrator.types.step_action_type.StepActionType"
    ]
    """<p>The action type of the step. You must run and update the status of a manual step for the workflow to continue after the completion of the step.</p>"""
    creation_time: NotRequired["str"]
    """<p>The time at which the step was created.</p>"""
    previous: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The previous step.</p>"""
    next: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The next step.</p>"""
    outputs: NotRequired[
        "capo_migrationhuborchestrator.types.step_output_list.StepOutputList"
    ]
    """<p>The outputs of the step.</p>"""
    step_automation_configuration: NotRequired[
        "capo_migrationhuborchestrator.types.step_automation_configuration.StepAutomationConfiguration"
    ]
    """<p>The custom script to run tests on source or target environments.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemplateStepResponse:
    out: GetTemplateStepResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("stepGroupId") is not None:
        out["step_group_id"] = data["stepGroupId"]
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("stepActionType") is not None:
        out["step_action_type"] = data["stepActionType"]
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("previous") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["previous"] = (
            capo_migrationhuborchestrator.types.string_list._deserialize_json(
                data["previous"]
            )
        )
    if data.get("next") is not None:
        import capo_migrationhuborchestrator.types.string_list

        out["next"] = capo_migrationhuborchestrator.types.string_list._deserialize_json(
            data["next"]
        )
    if data.get("outputs") is not None:
        import capo_migrationhuborchestrator.types.step_output_list

        out["outputs"] = (
            capo_migrationhuborchestrator.types.step_output_list._deserialize_json(
                data["outputs"]
            )
        )
    if data.get("stepAutomationConfiguration") is not None:
        import capo_migrationhuborchestrator.types.step_automation_configuration

        out["step_automation_configuration"] = (
            capo_migrationhuborchestrator.types.step_automation_configuration._deserialize_json(
                data["stepAutomationConfiguration"]
            )
        )
    return out
