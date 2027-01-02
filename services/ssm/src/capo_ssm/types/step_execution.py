"""Generated from Smithy shape ``com.amazonaws.ssm#StepExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.alarm_state_information_list
    import capo_ssm.types.automation_action_name
    import capo_ssm.types.automation_execution_status
    import capo_ssm.types.automation_parameter_map
    import capo_ssm.types.boolean
    import capo_ssm.types.date_time
    import capo_ssm.types.failure_details
    import capo_ssm.types.integer
    import capo_ssm.types.long
    import capo_ssm.types.normal_string_map
    import capo_ssm.types.parent_step_details
    import capo_ssm.types.string
    import capo_ssm.types.target_location
    import capo_ssm.types.targets
    import capo_ssm.types.valid_next_step_list


class StepExecution(TypedDict, closed=True):
    step_name: NotRequired["capo_ssm.types.string.String"]
    """<p>The name of this execution step.</p>"""
    action: NotRequired["capo_ssm.types.automation_action_name.AutomationActionName"]
    """<p>The action this step performs. The action determines the behavior of the step.</p>"""
    timeout_seconds: NotRequired["capo_ssm.types.long.Long"]
    """<p>The timeout seconds of the step.</p>"""
    on_failure: NotRequired["capo_ssm.types.string.String"]
    """<p>The action to take if the step fails. The default value is <code>Abort</code>.</p>"""
    max_attempts: NotRequired["capo_ssm.types.integer.Integer"]
    """<p>The maximum number of tries to run the action of the step. The default value is <code>1</code>.</p>"""
    execution_start_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>If a step has begun execution, this contains the time the step started. If the step is in Pending status, this field isn't populated.</p>"""
    execution_end_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>If a step has finished execution, this contains the time the execution ended. If the step hasn't yet concluded, this field isn't populated.</p>"""
    step_status: NotRequired[
        "capo_ssm.types.automation_execution_status.AutomationExecutionStatus"
    ]
    """<p>The execution status for this step.</p>"""
    response_code: NotRequired["capo_ssm.types.string.String"]
    """<p>The response code returned by the execution of the step.</p>"""
    inputs: NotRequired["capo_ssm.types.normal_string_map.NormalStringMap"]
    """<p>Fully-resolved values passed into the step before execution.</p>"""
    outputs: NotRequired[
        "capo_ssm.types.automation_parameter_map.AutomationParameterMap"
    ]
    """<p>Returned values from the execution of the step.</p>"""
    response: NotRequired["capo_ssm.types.string.String"]
    """<p>A message associated with the response code for an execution.</p>"""
    failure_message: NotRequired["capo_ssm.types.string.String"]
    """<p>If a step failed, this message explains why the execution failed.</p>"""
    warning_message: NotRequired["capo_ssm.types.string.String"]
    """<p>A message that describes a non-critical issue that occurred during the step execution. Present only if the step status includes a warning.</p>"""
    failure_details: NotRequired["capo_ssm.types.failure_details.FailureDetails"]
    """<p>Information about the Automation failure.</p>"""
    step_execution_id: NotRequired["capo_ssm.types.string.String"]
    """<p>The unique ID of a step execution.</p>"""
    overridden_parameters: NotRequired[
        "capo_ssm.types.automation_parameter_map.AutomationParameterMap"
    ]
    """<p>A user-specified list of parameters to override when running a step.</p>"""
    is_end: NotRequired["capo_ssm.types.boolean.Boolean"]
    """<p>The flag which can be used to end automation no matter whether the step succeeds or fails.</p>"""
    next_step: NotRequired["capo_ssm.types.string.String"]
    """<p>The next step after the step succeeds.</p>"""
    is_critical: NotRequired["capo_ssm.types.boolean.Boolean"]
    """<p>The flag which can be used to help decide whether the failure of current step leads to the Automation failure.</p>"""
    valid_next_steps: NotRequired[
        "capo_ssm.types.valid_next_step_list.ValidNextStepList"
    ]
    """<p>Strategies used when step fails, we support Continue and Abort. Abort will fail the automation when the step fails. Continue will ignore the failure of current step and allow automation to run the next step. With conditional branching, we add step:stepName to support the automation to go to another specific step.</p>"""
    targets: NotRequired["capo_ssm.types.targets.Targets"]
    """<p>The targets for the step execution.</p>"""
    target_location: NotRequired["capo_ssm.types.target_location.TargetLocation"]
    """<p>The combination of Amazon Web Services Regions and Amazon Web Services accounts targeted by the current Automation execution.</p>"""
    triggered_alarms: NotRequired[
        "capo_ssm.types.alarm_state_information_list.AlarmStateInformationList"
    ]
    """<p>The CloudWatch alarms that were invoked by the automation.</p>"""
    parent_step_details: NotRequired[
        "capo_ssm.types.parent_step_details.ParentStepDetails"
    ]
    """<p>Information about the parent step.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepExecution:
    out: StepExecution = {}  # type: ignore[typeddict-item]
    if data.get("StepName") is not None:
        out["step_name"] = data["StepName"]
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    if data.get("TimeoutSeconds") is not None:
        out["timeout_seconds"] = data["TimeoutSeconds"]
    if data.get("OnFailure") is not None:
        out["on_failure"] = data["OnFailure"]
    if data.get("MaxAttempts") is not None:
        out["max_attempts"] = data["MaxAttempts"]
    if data.get("ExecutionStartTime") is not None:
        import capo_ssm.types.date_time

        out["execution_start_time"] = (
            capo_ssm.types.date_time._deserialize_aws_json_1_1(
                data["ExecutionStartTime"]
            )
        )
    if data.get("ExecutionEndTime") is not None:
        import capo_ssm.types.date_time

        out["execution_end_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["ExecutionEndTime"]
        )
    if data.get("StepStatus") is not None:
        import capo_ssm.types.automation_execution_status

        out["step_status"] = (
            capo_ssm.types.automation_execution_status._deserialize_aws_json_1_1(
                data["StepStatus"]
            )
        )
    if data.get("ResponseCode") is not None:
        out["response_code"] = data["ResponseCode"]
    if data.get("Inputs") is not None:
        import capo_ssm.types.normal_string_map

        out["inputs"] = capo_ssm.types.normal_string_map._deserialize_aws_json_1_1(
            data["Inputs"]
        )
    if data.get("Outputs") is not None:
        import capo_ssm.types.automation_parameter_map

        out["outputs"] = (
            capo_ssm.types.automation_parameter_map._deserialize_aws_json_1_1(
                data["Outputs"]
            )
        )
    if data.get("Response") is not None:
        out["response"] = data["Response"]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("WarningMessage") is not None:
        out["warning_message"] = data["WarningMessage"]
    if data.get("FailureDetails") is not None:
        import capo_ssm.types.failure_details

        out["failure_details"] = (
            capo_ssm.types.failure_details._deserialize_aws_json_1_1(
                data["FailureDetails"]
            )
        )
    if data.get("StepExecutionId") is not None:
        out["step_execution_id"] = data["StepExecutionId"]
    if data.get("OverriddenParameters") is not None:
        import capo_ssm.types.automation_parameter_map

        out["overridden_parameters"] = (
            capo_ssm.types.automation_parameter_map._deserialize_aws_json_1_1(
                data["OverriddenParameters"]
            )
        )
    if data.get("IsEnd") is not None:
        out["is_end"] = data["IsEnd"]
    if data.get("NextStep") is not None:
        out["next_step"] = data["NextStep"]
    if data.get("IsCritical") is not None:
        out["is_critical"] = data["IsCritical"]
    if data.get("ValidNextSteps") is not None:
        import capo_ssm.types.valid_next_step_list

        out["valid_next_steps"] = (
            capo_ssm.types.valid_next_step_list._deserialize_aws_json_1_1(
                data["ValidNextSteps"]
            )
        )
    if data.get("Targets") is not None:
        import capo_ssm.types.targets

        out["targets"] = capo_ssm.types.targets._deserialize_aws_json_1_1(
            data["Targets"]
        )
    if data.get("TargetLocation") is not None:
        import capo_ssm.types.target_location

        out["target_location"] = (
            capo_ssm.types.target_location._deserialize_aws_json_1_1(
                data["TargetLocation"]
            )
        )
    if data.get("TriggeredAlarms") is not None:
        import capo_ssm.types.alarm_state_information_list

        out["triggered_alarms"] = (
            capo_ssm.types.alarm_state_information_list._deserialize_aws_json_1_1(
                data["TriggeredAlarms"]
            )
        )
    if data.get("ParentStepDetails") is not None:
        import capo_ssm.types.parent_step_details

        out["parent_step_details"] = (
            capo_ssm.types.parent_step_details._deserialize_aws_json_1_1(
                data["ParentStepDetails"]
            )
        )
    return out
