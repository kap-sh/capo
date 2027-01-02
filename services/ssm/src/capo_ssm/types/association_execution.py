"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.alarm_configuration
    import capo_ssm.types.alarm_state_information_list
    import capo_ssm.types.association_execution_id
    import capo_ssm.types.association_id
    import capo_ssm.types.association_version
    import capo_ssm.types.date_time
    import capo_ssm.types.resource_count_by_status
    import capo_ssm.types.status_name


class AssociationExecution(TypedDict, closed=True):
    association_id: NotRequired["capo_ssm.types.association_id.AssociationId"]
    """<p>The association ID.</p>"""
    association_version: NotRequired[
        "capo_ssm.types.association_version.AssociationVersion"
    ]
    """<p>The association version.</p>"""
    execution_id: NotRequired[
        "capo_ssm.types.association_execution_id.AssociationExecutionId"
    ]
    """<p>The execution ID for the association.</p>"""
    status: NotRequired["capo_ssm.types.status_name.StatusName"]
    """<p>The status of the association execution.</p>"""
    detailed_status: NotRequired["capo_ssm.types.status_name.StatusName"]
    """<p>Detailed status information about the execution.</p>"""
    created_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The time the execution started.</p>"""
    last_execution_date: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The date of the last execution.</p>"""
    resource_count_by_status: NotRequired[
        "capo_ssm.types.resource_count_by_status.ResourceCountByStatus"
    ]
    """<p>An aggregate status of the resources in the execution based on the status type.</p>"""
    alarm_configuration: NotRequired[
        "capo_ssm.types.alarm_configuration.AlarmConfiguration"
    ]
    triggered_alarms: NotRequired[
        "capo_ssm.types.alarm_state_information_list.AlarmStateInformationList"
    ]
    """<p>The CloudWatch alarms that were invoked by the association.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociationExecution:
    out: AssociationExecution = {}  # type: ignore[typeddict-item]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    if data.get("AssociationVersion") is not None:
        out["association_version"] = data["AssociationVersion"]
    if data.get("ExecutionId") is not None:
        out["execution_id"] = data["ExecutionId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("DetailedStatus") is not None:
        out["detailed_status"] = data["DetailedStatus"]
    if data.get("CreatedTime") is not None:
        import capo_ssm.types.date_time

        out["created_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    if data.get("LastExecutionDate") is not None:
        import capo_ssm.types.date_time

        out["last_execution_date"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["LastExecutionDate"]
        )
    if data.get("ResourceCountByStatus") is not None:
        out["resource_count_by_status"] = data["ResourceCountByStatus"]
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
    return out
