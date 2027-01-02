"""Generated from Smithy shape ``com.amazonaws.backup#ReportPlan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.report_delivery_channel
    import capo_backup.types.report_plan_description
    import capo_backup.types.report_plan_name
    import capo_backup.types.report_setting
    import capo_backup.types.string
    import capo_backup.types.timestamp


class ReportPlan(TypedDict, closed=True):
    report_plan_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies a resource. The format of the ARN depends on the resource type.</p>"""
    report_plan_name: NotRequired["capo_backup.types.report_plan_name.ReportPlanName"]
    """<p>The unique name of the report plan. This name is between 1 and 256 characters starting with a letter, and consisting of letters (a-z, A-Z), numbers (0-9), and underscores (_).</p>"""
    report_plan_description: NotRequired[
        "capo_backup.types.report_plan_description.ReportPlanDescription"
    ]
    """<p>An optional description of the report plan with a maximum 1,024 characters.</p>"""
    report_setting: NotRequired["capo_backup.types.report_setting.ReportSetting"]
    """<p>Identifies the report template for the report. Reports are built using a report template. The report templates are:</p> <p> <code>RESOURCE_COMPLIANCE_REPORT | CONTROL_COMPLIANCE_REPORT | BACKUP_JOB_REPORT | COPY_JOB_REPORT | RESTORE_JOB_REPORT</code> </p> <p>If the report template is <code>RESOURCE_COMPLIANCE_REPORT</code> or <code>CONTROL_COMPLIANCE_REPORT</code>, this API resource also describes the report coverage by Amazon Web Services Regions and frameworks.</p>"""
    report_delivery_channel: NotRequired[
        "capo_backup.types.report_delivery_channel.ReportDeliveryChannel"
    ]
    """<p>Contains information about where and how to deliver your reports, specifically your Amazon S3 bucket name, S3 key prefix, and the formats of your reports.</p>"""
    deployment_status: NotRequired["capo_backup.types.string.string"]
    """<p>The deployment status of a report plan. The statuses are:</p> <p> <code>CREATE_IN_PROGRESS | UPDATE_IN_PROGRESS | DELETE_IN_PROGRESS | COMPLETED</code> </p>"""
    creation_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a report plan is created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    last_attempted_execution_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a report job associated with this report plan last attempted to run, in Unix format and Coordinated Universal Time (UTC). The value of <code>LastAttemptedExecutionTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""
    last_successful_execution_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time that a report job associated with this report plan last successfully ran, in Unix format and Coordinated Universal Time (UTC). The value of <code>LastSuccessfulExecutionTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReportPlan:
    out: ReportPlan = {}  # type: ignore[typeddict-item]
    if data.get("ReportPlanArn") is not None:
        out["report_plan_arn"] = data["ReportPlanArn"]
    if data.get("ReportPlanName") is not None:
        out["report_plan_name"] = data["ReportPlanName"]
    if data.get("ReportPlanDescription") is not None:
        out["report_plan_description"] = data["ReportPlanDescription"]
    if data.get("ReportSetting") is not None:
        import capo_backup.types.report_setting

        out["report_setting"] = capo_backup.types.report_setting._deserialize_json(
            data["ReportSetting"]
        )
    if data.get("ReportDeliveryChannel") is not None:
        import capo_backup.types.report_delivery_channel

        out["report_delivery_channel"] = (
            capo_backup.types.report_delivery_channel._deserialize_json(
                data["ReportDeliveryChannel"]
            )
        )
    if data.get("DeploymentStatus") is not None:
        out["deployment_status"] = data["DeploymentStatus"]
    if data.get("CreationTime") is not None:
        import capo_backup.types.timestamp

        out["creation_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("LastAttemptedExecutionTime") is not None:
        import capo_backup.types.timestamp

        out["last_attempted_execution_time"] = (
            capo_backup.types.timestamp._deserialize_json(
                data["LastAttemptedExecutionTime"]
            )
        )
    if data.get("LastSuccessfulExecutionTime") is not None:
        import capo_backup.types.timestamp

        out["last_successful_execution_time"] = (
            capo_backup.types.timestamp._deserialize_json(
                data["LastSuccessfulExecutionTime"]
            )
        )
    return out
