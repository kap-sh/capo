"""Generated from Smithy shape ``com.amazonaws.ssm#AutomationExecutionMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.alarm_configuration
    import capo_ssm.types.alarm_state_information_list
    import capo_ssm.types.automation_execution_id
    import capo_ssm.types.automation_execution_status
    import capo_ssm.types.automation_parameter_key
    import capo_ssm.types.automation_parameter_map
    import capo_ssm.types.automation_subtype
    import capo_ssm.types.automation_type
    import capo_ssm.types.change_request_name
    import capo_ssm.types.date_time
    import capo_ssm.types.document_name
    import capo_ssm.types.document_version
    import capo_ssm.types.execution_mode
    import capo_ssm.types.max_concurrency
    import capo_ssm.types.max_errors
    import capo_ssm.types.resolved_targets
    import capo_ssm.types.runbooks
    import capo_ssm.types.string
    import capo_ssm.types.target_locations_url
    import capo_ssm.types.target_maps
    import capo_ssm.types.targets


class AutomationExecutionMetadata(TypedDict, closed=True):
    automation_execution_id: NotRequired[
        "capo_ssm.types.automation_execution_id.AutomationExecutionId"
    ]
    """<p>The execution ID.</p>"""
    document_name: NotRequired["capo_ssm.types.document_name.DocumentName"]
    """<p>The name of the Automation runbook used during execution.</p>"""
    document_version: NotRequired["capo_ssm.types.document_version.DocumentVersion"]
    """<p>The document version used during the execution.</p>"""
    automation_execution_status: NotRequired[
        "capo_ssm.types.automation_execution_status.AutomationExecutionStatus"
    ]
    """<p>The status of the execution.</p>"""
    execution_start_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time the execution started.</p>"""
    execution_end_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time the execution finished. This isn't populated if the execution is still in progress.</p>"""
    executed_by: NotRequired["capo_ssm.types.string.String"]
    """<p>The IAM role ARN of the user who ran the automation.</p>"""
    log_file: NotRequired["capo_ssm.types.string.String"]
    """<p>An S3 bucket where execution information is stored.</p>"""
    outputs: NotRequired[
        "capo_ssm.types.automation_parameter_map.AutomationParameterMap"
    ]
    """<p>The list of execution outputs as defined in the Automation runbook.</p>"""
    mode: NotRequired["capo_ssm.types.execution_mode.ExecutionMode"]
    """<p>The Automation execution mode.</p>"""
    parent_automation_execution_id: NotRequired[
        "capo_ssm.types.automation_execution_id.AutomationExecutionId"
    ]
    """<p>The execution ID of the parent automation.</p>"""
    current_step_name: NotRequired["capo_ssm.types.string.String"]
    """<p>The name of the step that is currently running.</p>"""
    current_action: NotRequired["capo_ssm.types.string.String"]
    """<p>The action of the step that is currently running.</p>"""
    failure_message: NotRequired["capo_ssm.types.string.String"]
    """<p>A message that describes a failure that occurred during the automation execution.</p>"""
    warning_message: NotRequired["capo_ssm.types.string.String"]
    """<p>A message that describes a non-critical issue that occurred during the automation execution.</p>"""
    target_parameter_name: NotRequired[
        "capo_ssm.types.automation_parameter_key.AutomationParameterKey"
    ]
    """<p>The list of execution outputs as defined in the Automation runbook.</p>"""
    targets: NotRequired["capo_ssm.types.targets.Targets"]
    """<p>The targets defined by the user when starting the automation.</p>"""
    target_maps: NotRequired["capo_ssm.types.target_maps.TargetMaps"]
    """<p>The specified key-value mapping of document parameters to target resources.</p>"""
    resolved_targets: NotRequired["capo_ssm.types.resolved_targets.ResolvedTargets"]
    """<p>A list of targets that resolved during the execution.</p>"""
    max_concurrency: NotRequired["capo_ssm.types.max_concurrency.MaxConcurrency"]
    """<p>The <code>MaxConcurrency</code> value specified by the user when starting the automation.</p>"""
    max_errors: NotRequired["capo_ssm.types.max_errors.MaxErrors"]
    """<p>The <code>MaxErrors</code> value specified by the user when starting the automation.</p>"""
    target: NotRequired["capo_ssm.types.string.String"]
    """<p>The list of execution outputs as defined in the Automation runbook.</p>"""
    automation_type: NotRequired["capo_ssm.types.automation_type.AutomationType"]
    """<p>Use this filter with <a>DescribeAutomationExecutions</a>. Specify either Local or CrossAccount. CrossAccount is an Automation that runs in multiple Amazon Web Services Regions and Amazon Web Services accounts. For more information, see <a href="https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-automation-multiple-accounts-and-regions.html">Running automations in multiple Amazon Web Services Regions and accounts</a> in the <i>Amazon Web Services Systems Manager User Guide</i>. </p>"""
    alarm_configuration: NotRequired[
        "capo_ssm.types.alarm_configuration.AlarmConfiguration"
    ]
    """<p>The details for the CloudWatch alarm applied to your automation.</p>"""
    triggered_alarms: NotRequired[
        "capo_ssm.types.alarm_state_information_list.AlarmStateInformationList"
    ]
    """<p>The CloudWatch alarm that was invoked by the automation.</p>"""
    target_locations_url: NotRequired[
        "capo_ssm.types.target_locations_url.TargetLocationsURL"
    ]
    """<p>A publicly accessible URL for a file that contains the <code>TargetLocations</code> body. Currently, only files in presigned Amazon S3 buckets are supported</p>"""
    automation_subtype: NotRequired[
        "capo_ssm.types.automation_subtype.AutomationSubtype"
    ]
    """<p>The subtype of the Automation operation. Currently, the only supported value is <code>ChangeRequest</code>.</p>"""
    scheduled_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The date and time the Automation operation is scheduled to start.</p>"""
    runbooks: NotRequired["capo_ssm.types.runbooks.Runbooks"]
    """<p>Information about the Automation runbooks that are run during a runbook workflow in Change Manager.</p> <note> <p>The Automation runbooks specified for the runbook workflow can't run until all required approvals for the change request have been received.</p> </note>"""
    ops_item_id: NotRequired["capo_ssm.types.string.String"]
    """<p>The ID of an OpsItem that is created to represent a Change Manager change request.</p>"""
    association_id: NotRequired["capo_ssm.types.string.String"]
    """<p>The ID of a State Manager association used in the Automation operation.</p>"""
    change_request_name: NotRequired[
        "capo_ssm.types.change_request_name.ChangeRequestName"
    ]
    """<p>The name of the Change Manager change request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AutomationExecutionMetadata:
    out: AutomationExecutionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("AutomationExecutionId") is not None:
        out["automation_execution_id"] = data["AutomationExecutionId"]
    if data.get("DocumentName") is not None:
        out["document_name"] = data["DocumentName"]
    if data.get("DocumentVersion") is not None:
        out["document_version"] = data["DocumentVersion"]
    if data.get("AutomationExecutionStatus") is not None:
        import capo_ssm.types.automation_execution_status

        out["automation_execution_status"] = (
            capo_ssm.types.automation_execution_status._deserialize_aws_json_1_1(
                data["AutomationExecutionStatus"]
            )
        )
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
    if data.get("ExecutedBy") is not None:
        out["executed_by"] = data["ExecutedBy"]
    if data.get("LogFile") is not None:
        out["log_file"] = data["LogFile"]
    if data.get("Outputs") is not None:
        import capo_ssm.types.automation_parameter_map

        out["outputs"] = (
            capo_ssm.types.automation_parameter_map._deserialize_aws_json_1_1(
                data["Outputs"]
            )
        )
    if data.get("Mode") is not None:
        import capo_ssm.types.execution_mode

        out["mode"] = capo_ssm.types.execution_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    if data.get("ParentAutomationExecutionId") is not None:
        out["parent_automation_execution_id"] = data["ParentAutomationExecutionId"]
    if data.get("CurrentStepName") is not None:
        out["current_step_name"] = data["CurrentStepName"]
    if data.get("CurrentAction") is not None:
        out["current_action"] = data["CurrentAction"]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("WarningMessage") is not None:
        out["warning_message"] = data["WarningMessage"]
    if data.get("TargetParameterName") is not None:
        out["target_parameter_name"] = data["TargetParameterName"]
    if data.get("Targets") is not None:
        import capo_ssm.types.targets

        out["targets"] = capo_ssm.types.targets._deserialize_aws_json_1_1(
            data["Targets"]
        )
    if data.get("TargetMaps") is not None:
        import capo_ssm.types.target_maps

        out["target_maps"] = capo_ssm.types.target_maps._deserialize_aws_json_1_1(
            data["TargetMaps"]
        )
    if data.get("ResolvedTargets") is not None:
        import capo_ssm.types.resolved_targets

        out["resolved_targets"] = (
            capo_ssm.types.resolved_targets._deserialize_aws_json_1_1(
                data["ResolvedTargets"]
            )
        )
    if data.get("MaxConcurrency") is not None:
        out["max_concurrency"] = data["MaxConcurrency"]
    if data.get("MaxErrors") is not None:
        out["max_errors"] = data["MaxErrors"]
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    if data.get("AutomationType") is not None:
        import capo_ssm.types.automation_type

        out["automation_type"] = (
            capo_ssm.types.automation_type._deserialize_aws_json_1_1(
                data["AutomationType"]
            )
        )
    if data.get("AlarmConfiguration") is not None:
        import capo_ssm.types.alarm_configuration

        out["alarm_configuration"] = (
            capo_ssm.types.alarm_configuration._deserialize_aws_json_1_1(
                data["AlarmConfiguration"]
            )
        )
    if data.get("TriggeredAlarms") is not None:
        import capo_ssm.types.alarm_state_information_list

        out["triggered_alarms"] = (
            capo_ssm.types.alarm_state_information_list._deserialize_aws_json_1_1(
                data["TriggeredAlarms"]
            )
        )
    if data.get("TargetLocationsURL") is not None:
        out["target_locations_url"] = data["TargetLocationsURL"]
    if data.get("AutomationSubtype") is not None:
        import capo_ssm.types.automation_subtype

        out["automation_subtype"] = (
            capo_ssm.types.automation_subtype._deserialize_aws_json_1_1(
                data["AutomationSubtype"]
            )
        )
    if data.get("ScheduledTime") is not None:
        import capo_ssm.types.date_time

        out["scheduled_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["ScheduledTime"]
        )
    if data.get("Runbooks") is not None:
        import capo_ssm.types.runbooks

        out["runbooks"] = capo_ssm.types.runbooks._deserialize_aws_json_1_1(
            data["Runbooks"]
        )
    if data.get("OpsItemId") is not None:
        out["ops_item_id"] = data["OpsItemId"]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    if data.get("ChangeRequestName") is not None:
        out["change_request_name"] = data["ChangeRequestName"]
    return out
