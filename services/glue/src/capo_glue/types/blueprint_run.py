"""Generated from Smithy shape ``com.amazonaws.glue#BlueprintRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_parameters
    import capo_glue.types.blueprint_run_state
    import capo_glue.types.id_string
    import capo_glue.types.message_string
    import capo_glue.types.name_string
    import capo_glue.types.orchestration_iam_role_arn
    import capo_glue.types.orchestration_name_string
    import capo_glue.types.timestamp_value


class BlueprintRun(TypedDict, closed=True):
    blueprint_name: NotRequired[
        "capo_glue.types.orchestration_name_string.OrchestrationNameString"
    ]
    """<p>The name of the blueprint.</p>"""
    run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The run ID for this blueprint run.</p>"""
    workflow_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of a workflow that is created as a result of a successful blueprint run. If a blueprint run has an error, there will not be a workflow created.</p>"""
    state: NotRequired["capo_glue.types.blueprint_run_state.BlueprintRunState"]
    """<p>The state of the blueprint run. Possible values are:</p> <ul> <li> <p>Running — The blueprint run is in progress.</p> </li> <li> <p>Succeeded — The blueprint run completed successfully.</p> </li> <li> <p>Failed — The blueprint run failed and rollback is complete.</p> </li> <li> <p>Rolling Back — The blueprint run failed and rollback is in progress.</p> </li> </ul>"""
    started_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time that the blueprint run started.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time that the blueprint run completed.</p>"""
    error_message: NotRequired["capo_glue.types.message_string.MessageString"]
    """<p>Indicates any errors that are seen while running the blueprint.</p>"""
    rollback_error_message: NotRequired["capo_glue.types.message_string.MessageString"]
    """<p>If there are any errors while creating the entities of a workflow, we try to roll back the created entities until that point and delete them. This attribute indicates the errors seen while trying to delete the entities that are created.</p>"""
    parameters: NotRequired["capo_glue.types.blueprint_parameters.BlueprintParameters"]
    """<p>The blueprint parameters as a string. You will have to provide a value for each key that is required from the parameter spec that is defined in the <code>Blueprint$ParameterSpec</code>.</p>"""
    role_arn: NotRequired[
        "capo_glue.types.orchestration_iam_role_arn.OrchestrationIAMRoleArn"
    ]
    """<p>The role ARN. This role will be assumed by the Glue service and will be used to create the workflow and other entities of a workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BlueprintRun:
    out: BlueprintRun = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintName") is not None:
        out["blueprint_name"] = data["BlueprintName"]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    if data.get("WorkflowName") is not None:
        out["workflow_name"] = data["WorkflowName"]
    if data.get("State") is not None:
        import capo_glue.types.blueprint_run_state

        out["state"] = capo_glue.types.blueprint_run_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp_value

        out["started_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp_value

        out["completed_on"] = capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("RollbackErrorMessage") is not None:
        out["rollback_error_message"] = data["RollbackErrorMessage"]
    if data.get("Parameters") is not None:
        out["parameters"] = data["Parameters"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
