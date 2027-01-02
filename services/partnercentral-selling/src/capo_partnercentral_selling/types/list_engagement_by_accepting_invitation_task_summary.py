"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementByAcceptingInvitationTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.engagement_invitation_identifier
    import capo_partnercentral_selling.types.opportunity_identifier
    import capo_partnercentral_selling.types.reason_code
    import capo_partnercentral_selling.types.resource_snapshot_job_identifier
    import capo_partnercentral_selling.types.task_arn
    import capo_partnercentral_selling.types.task_identifier
    import capo_partnercentral_selling.types.task_status


class ListEngagementByAcceptingInvitationTaskSummary(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_partnercentral_selling.types.task_identifier.TaskIdentifier"
    ]
    """<p>Unique identifier of the task.</p>"""
    task_arn: NotRequired["capo_partnercentral_selling.types.task_arn.TaskArn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the task.</p>"""
    start_time: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>Task start timestamp.</p>"""
    task_status: NotRequired["capo_partnercentral_selling.types.task_status.TaskStatus"]
    """<p>Status of the task.</p>"""
    message: NotRequired["str"]
    """<p>Detailed message describing the failure and possible recovery steps.</p>"""
    reason_code: NotRequired["capo_partnercentral_selling.types.reason_code.ReasonCode"]
    """<p>A code pointing to the specific reason for the failure.</p>"""
    opportunity_id: NotRequired[
        "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
    ]
    """<p> Unique identifier of opportunity that was created. </p>"""
    resource_snapshot_job_id: NotRequired[
        "capo_partnercentral_selling.types.resource_snapshot_job_identifier.ResourceSnapshotJobIdentifier"
    ]
    """<p>Unique identifier of the resource snapshot job that was created.</p>"""
    engagement_invitation_id: NotRequired[
        "capo_partnercentral_selling.types.engagement_invitation_identifier.EngagementInvitationIdentifier"
    ]
    """<p> The unique identifier of the engagement invitation that was accepted. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ListEngagementByAcceptingInvitationTaskSummary:
    out: ListEngagementByAcceptingInvitationTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("StartTime") is not None:
        import capo_partnercentral_selling.types.date_time

        out["start_time"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["StartTime"]
            )
        )
    if data.get("TaskStatus") is not None:
        import capo_partnercentral_selling.types.task_status

        out["task_status"] = (
            capo_partnercentral_selling.types.task_status._deserialize_aws_json_1_0(
                data["TaskStatus"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ReasonCode") is not None:
        import capo_partnercentral_selling.types.reason_code

        out["reason_code"] = (
            capo_partnercentral_selling.types.reason_code._deserialize_aws_json_1_0(
                data["ReasonCode"]
            )
        )
    if data.get("OpportunityId") is not None:
        out["opportunity_id"] = data["OpportunityId"]
    if data.get("ResourceSnapshotJobId") is not None:
        out["resource_snapshot_job_id"] = data["ResourceSnapshotJobId"]
    if data.get("EngagementInvitationId") is not None:
        out["engagement_invitation_id"] = data["EngagementInvitationId"]
    return out
