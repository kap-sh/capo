"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#WorkflowStepSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.owner
    import capo_migrationhuborchestrator.types.step_action_type
    import capo_migrationhuborchestrator.types.step_status
    import capo_migrationhuborchestrator.types.string_list


class WorkflowStepSummary(TypedDict, closed=True):
    step_id: NotRequired["str"]
    """<p>The ID of the step.</p>"""
    name: NotRequired["str"]
    """<p>The name of the step.</p>"""
    step_action_type: NotRequired[
        "capo_migrationhuborchestrator.types.step_action_type.StepActionType"
    ]
    """<p>The action type of the step. You must run and update the status of a manual step for the workflow to continue after the completion of the step.</p>"""
    owner: NotRequired["capo_migrationhuborchestrator.types.owner.Owner"]
    """<p>The owner of the step.</p>"""
    previous: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The previous step.</p>"""
    next: NotRequired["capo_migrationhuborchestrator.types.string_list.StringList"]
    """<p>The next step.</p>"""
    status: NotRequired["capo_migrationhuborchestrator.types.step_status.StepStatus"]
    """<p>The status of the step.</p>"""
    status_message: NotRequired["str"]
    """<p>The status message of the migration workflow.</p>"""
    no_of_srv_completed: NotRequired["int"]
    """<p>The number of servers that have been migrated.</p>"""
    no_of_srv_failed: NotRequired["int"]
    """<p>The number of servers that have failed to migrate.</p>"""
    total_no_of_srv: NotRequired["int"]
    """<p>The total number of servers that have been migrated.</p>"""
    description: NotRequired["str"]
    """<p>The description of the step.</p>"""
    script_location: NotRequired["str"]
    """<p>The location of the script.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowStepSummary:
    out: WorkflowStepSummary = {}  # type: ignore[typeddict-item]
    if data.get("stepId") is not None:
        out["step_id"] = data["stepId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("stepActionType") is not None:
        out["step_action_type"] = data["stepActionType"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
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
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("noOfSrvCompleted") is not None:
        out["no_of_srv_completed"] = data["noOfSrvCompleted"]
    if data.get("noOfSrvFailed") is not None:
        out["no_of_srv_failed"] = data["noOfSrvFailed"]
    if data.get("totalNoOfSrv") is not None:
        out["total_no_of_srv"] = data["totalNoOfSrv"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("scriptLocation") is not None:
        out["script_location"] = data["scriptLocation"]
    return out
