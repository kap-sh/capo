"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementFromOpportunityTaskSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.engagement_identifier
    import capo_partnercentral_selling.types.engagement_invitation_identifier
    import capo_partnercentral_selling.types.opportunity_identifier
    import capo_partnercentral_selling.types.reason_code
    import capo_partnercentral_selling.types.resource_snapshot_job_identifier
    import capo_partnercentral_selling.types.task_arn
    import capo_partnercentral_selling.types.task_identifier
    import capo_partnercentral_selling.types.task_status


class ListEngagementFromOpportunityTaskSummary(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_partnercentral_selling.types.task_identifier.TaskIdentifier"
    ]
    """<p>A unique identifier for a specific task.</p>"""
    task_arn: NotRequired["capo_partnercentral_selling.types.task_arn.TaskArn"]
    """<p>The Amazon Resource Name (ARN) uniquely identifying this task within AWS. This ARN can be used for referencing the task in other AWS services or APIs. </p>"""
    start_time: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The timestamp indicating when the task was initiated, in RFC 3339 5.6 date-time format.</p>"""
    task_status: NotRequired["capo_partnercentral_selling.types.task_status.TaskStatus"]
    """<p> The current status of the task. </p>"""
    message: NotRequired["str"]
    """<p> A detailed message providing additional information about the task, especially useful in case of failures. This field may contain error details or other relevant information about the task's execution </p>"""
    reason_code: NotRequired["capo_partnercentral_selling.types.reason_code.ReasonCode"]
    """<p>A code indicating the specific reason for a task failure. This field is populated when the task status is FAILED and provides a categorized reason for the failure. </p>"""
    opportunity_id: NotRequired[
        "capo_partnercentral_selling.types.opportunity_identifier.OpportunityIdentifier"
    ]
    """<p>The unique identifier of the original Opportunity from which the Engagement is being created. This field helps track the source of the Engagement creation task. </p>"""
    resource_snapshot_job_id: NotRequired[
        "capo_partnercentral_selling.types.resource_snapshot_job_identifier.ResourceSnapshotJobIdentifier"
    ]
    """<p>The identifier of the resource snapshot job associated with this task, if a snapshot was created as part of the Engagement creation process. </p>"""
    engagement_id: NotRequired[
        "capo_partnercentral_selling.types.engagement_identifier.EngagementIdentifier"
    ]
    """<p> The unique identifier of the engagement created as a result of the task. This field is populated when the task is completed successfully. </p>"""
    engagement_invitation_id: NotRequired[
        "capo_partnercentral_selling.types.engagement_invitation_identifier.EngagementInvitationIdentifier"
    ]
    """<p>The unique identifier of the Engagement Invitation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListEngagementFromOpportunityTaskSummary) -> dict:
    out: dict = {}
    if "task_id" in value:
        out["TaskId"] = value["task_id"]
    if "task_arn" in value:
        out["TaskArn"] = value["task_arn"]
    if "start_time" in value:
        import capo_partnercentral_selling.types.date_time

        out["StartTime"] = (
            capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
                value["start_time"]
            )
        )
    if "task_status" in value:
        import capo_partnercentral_selling.types.task_status

        out["TaskStatus"] = (
            capo_partnercentral_selling.types.task_status.serialize_aws_json_1_0(
                value["task_status"]
            )
        )
    if "message" in value:
        out["Message"] = value["message"]
    if "reason_code" in value:
        import capo_partnercentral_selling.types.reason_code

        out["ReasonCode"] = (
            capo_partnercentral_selling.types.reason_code.serialize_aws_json_1_0(
                value["reason_code"]
            )
        )
    if "opportunity_id" in value:
        out["OpportunityId"] = value["opportunity_id"]
    if "resource_snapshot_job_id" in value:
        out["ResourceSnapshotJobId"] = value["resource_snapshot_job_id"]
    if "engagement_id" in value:
        out["EngagementId"] = value["engagement_id"]
    if "engagement_invitation_id" in value:
        out["EngagementInvitationId"] = value["engagement_invitation_id"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListEngagementFromOpportunityTaskSummary:
    out: ListEngagementFromOpportunityTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("StartTime") is not None:
        import capo_partnercentral_selling.types.date_time

        out["start_time"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["StartTime"]
            )
        )
    if data.get("TaskStatus") is not None:
        import capo_partnercentral_selling.types.task_status

        out["task_status"] = (
            capo_partnercentral_selling.types.task_status.deserialize_aws_json_1_0(
                data["TaskStatus"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ReasonCode") is not None:
        import capo_partnercentral_selling.types.reason_code

        out["reason_code"] = (
            capo_partnercentral_selling.types.reason_code.deserialize_aws_json_1_0(
                data["ReasonCode"]
            )
        )
    if data.get("OpportunityId") is not None:
        out["opportunity_id"] = data["OpportunityId"]
    if data.get("ResourceSnapshotJobId") is not None:
        out["resource_snapshot_job_id"] = data["ResourceSnapshotJobId"]
    if data.get("EngagementId") is not None:
        out["engagement_id"] = data["EngagementId"]
    if data.get("EngagementInvitationId") is not None:
        out["engagement_invitation_id"] = data["EngagementInvitationId"]
    return out
